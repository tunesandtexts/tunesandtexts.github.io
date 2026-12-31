#!/usr/bin/env python3
"""Build the site data (site-data/*.json) for tunesandtexts.github.io from a
Tunes and Texts release folder (CSV export of DATA v90 / Master v16 / texts v9).

usage: python3 build_site_data.py <release folder> <out folder>

Reads only data/core/*.csv. Writes:
  texts.json     one array per text  [id, lang, first line, author, meter, parent, parent badge, flags, year]
  tunes.json     one array per Zahn tune
  links.json     text-tune links     [text id, tune no, relation, badge]
  appear.json    hymnal appearances  [text id, hymnal code, number, printed first line]
  hymnals.json   hymnal list
  tunenames.json Zahn no -> hymnary tune names (for 'listen / scores' links)
  cpdl.json      text ID -> [CPDL text page, [[work, composer, catalogue no.]]] (outlinks.py, 2026-12-01)
  nordic.json    Nordic tune index + Nordic names of Zahn tunes; zsources.json Zahn's source list (nordic_site.py, 2026-12-16)
  tunelinks.json Zahn no -> {bwv: [[BWV, heading]], x: [[label, url]], pg: [[label, url, note]]} (outlinks.py, 2026-12-01; pg = settings_pages.py, 2026-12-14)
  people.json    author / translator / composer index
  details/<bucket>.json   every non-empty column of each row, for the scholar view
  meta.json      counts + build date
"""
import csv, json, os, re, sys, collections, unicodedata, datetime, difflib

REL, OUT = sys.argv[1], sys.argv[2]
CORE = os.path.join(REL, 'data', 'core')
os.makedirs(os.path.join(OUT, 'details'), exist_ok=True)


def rd(name):
    with open(os.path.join(CORE, name), encoding='utf-8-sig') as f:
        return list(csv.DictReader(f))


def clean(s):
    return re.sub(r'\s+', ' ', (s or '').replace(' ', ' ')).strip()


def slug(s):
    s = unicodedata.normalize('NFKD', s)
    s = ''.join(c for c in s if not unicodedata.combining(c))
    s = re.sub(r'[^A-Za-z0-9]+', '-', s).strip('-').lower()
    return s or 'x'


def badge(s):
    """Map a free-text status/basis to '', 'p' (probable), 'c' (check), 'x' (rejected)."""
    s = clean(s).lower()
    if not s:
        return ''
    if s.startswith('rejected'):
        return 'x'
    if re.match(r'(check|review|ambiguous|not identified|uncertain)', s):
        return 'c'
    if re.match(r'(confirmed|certain|accepted|exact|melody confirmed|own melody)', s) and 'probable' not in s[:40]:
        return ''
    if re.search(r'\bcheck\b', s[:60]):
        return 'c'
    if re.search(r'probable|provisional|fuzzy|prefix|\bkn\b|\bsc\b|\bjv\b|possible|scanned text', s):
        return 'p'
    return ''


# ---------------------------------------------------------------- details
details = collections.defaultdict(dict)


def bucket(key):
    m = re.match(r'([A-Z]{2})-(\d+)', key)
    if m:
        return f'{m.group(1)}{int(m.group(2)) // 250}'
    m = re.match(r'(\d+)', key)
    return f'Z{int(m.group(1)) // 250}' if m else 'misc'


def row_fields(row):
    """[[column, value, url?], ...] — 'X URL' columns are folded into X."""
    out = []
    keys = list(row.keys())
    for k in keys:
        if k.endswith(' URL') and k[:-4] in row:
            continue
        v = clean(row[k])
        u = clean(row.get(k + ' URL', ''))
        if not v and not u:
            continue
        if v.startswith('http') and not u:
            u = v
        out.append([k, v, u] if u else [k, v])
    return out


def add_detail(key, section, fields):
    details[bucket(key)].setdefault(key, []).append([section, fields])


# ---------------------------------------------------------------- texts
texts = {}   # id -> list
LANG = {'Danish': 'da', 'Norwegian': 'no', 'Swedish': 'sv', 'Nynorsk': 'nn', 'Finnish': 'fi',
        'Czech': 'cs', 'Slovak': 'sk', 'Polish': 'pl', 'Spanish': 'es',
        'Icelandic': 'is', 'Faroese': 'fo',   # is/fo: 2026-12-14 (DATA v194)
        'Lithuanian': 'lt', 'Greenlandic': 'kl'}   # lt/kl: 2026-12-14 (DATA v197–v198)
ID_RE = re.compile(r'\b(?:DE|DA|NO|SV|FI|CS|SK|PL|ES|IS|FO|LT|KL|EN)-\d{4,5}\b')


def first_id(s):
    m = ID_RE.search(s or '')
    return m.group(0) if m else ''


def year_of(s):
    m = re.search(r'\b(1[2-9]\d\d|20[0-2]\d)\b', s or '')
    return m.group(1) if m else ''


def put(tid, lang, first, author, meter, parent, pb, flags, year='', basis=''):
    basis = clean(basis)
    if len(basis) > 400:
        basis = basis[:397] + '…'
    texts[tid] = [tid, lang, clean(first), clean(author), clean(meter), parent, pb, flags, year, basis]


# German: Zahn register
for r in rd('zahn_texts.csv'):
    tid = r['Text ID']
    first = r['First line (cleaned)']
    for c in ['First line correction (QC2 r4 2026-11-15)', 'First line correction (QC2 r5 2026-11-16)',
              'First line correction (QC3 2026-11-20)']:
        v = clean(r.get(c))
        if v and not v.upper().startswith('NOT '):
            first = v
    flags = []
    if clean(r.get('First line correction (QC2 r4 2026-11-15)')).upper().startswith('NOT '):
        flags.append('nd')
    # secular songs (2026-12-01): Zahn's '(weltl.)' is kept as a flag, not in the first line
    if re.search(r'\(weltl[.,]\)', first) or 'Secular song' in clean(r.get('Owner review (2026-12-01)')):
        first = re.sub(r'\s*\.?\s*\(weltl[.,]\)\s*$', '', first).rstrip(' .')
        flags.append('weltl')
    author = clean(r.get('Author (corrected or added, 2026-12-23)')) or clean(r.get('Author (Carver post, QC2 r5)')) or clean(r['Text author'])
    if author == '?':
        author = ''
    put(tid, 'de', first, author, r['Meter (normalized)'], '', '', flags, clean(r['Earliest own-tune year']))
    add_detail(tid, 'Zahn text register (zahn_texts.csv)', row_fields(r))

# German: added by the project
for r in rd('de_texts_added.csv'):
    tid = r['Text ID']
    st = clean(r['Status'])
    flags = ['added']
    if st.upper().startswith('DUPLICATE'):
        flags.append('dup:' + first_id(st[9:]))
    if st.upper().startswith('NOT A GERMAN') or clean(r['First-line QC (2026-11-13)']).upper().startswith('NOT '):
        flags.append('nd')
    if st.lower().startswith('title only'):
        flags.append('title')
    first = clean(r.get('First line, fuller form (Carver post, QC2 r5)')) or r['First line (KGB 1862 spelling)']
    author = (clean(r.get('Author (Carver post, QC2 r5)')) or clean(r.get('Author (hymnary German page, QC2 r4)'))
              or clean(r.get('Author (hymnary, 2026-11-14)')))
    # 2026-12-22: the year of the 2026-12-09 dating pass too; 'yb' = the text is at latest from that year (shown as "by 1738")
    ys = [(year_of(r.get('Date (first known)')), clean(r.get('Date (first known)')).lower().startswith('by')),
          (year_of(r.get('Year (2026-12-09)')), ' by' in ' ' + clean(r.get('Year kind (2026-12-09)')).lower() or clean(r.get('Year kind (2026-12-09)')).lower().startswith('mentioned'))]
    ys = sorted(y for y in ys if y[0])
    if ys and ys[0][1]:
        flags.append('yb')
    put(tid, 'de', first, author, r['Meter (normalized)'], '', '', flags, ys[0][0] if ys else '')
    add_detail(tid, 'German text added by the project (de_texts_added.csv)', row_fields(r))

def julian_url(page):
    """Julian, Dictionary of Hymnology (1907), on archive.org: vol. 1 (pp. 1-878) has no page numbers, so its
    leaves are addressed as n<page+23> (checked on pp. 320, 677, 760, 836, 872); vol. 2 uses the printed page numbers
    (checked on pp. 880, 881, 909, 1369, 1749)."""
    p = int(page)
    if p <= 878:
        return f'https://archive.org/details/dictionaryofhymn01lond/page/n{p + 23}/mode/1up'
    return f'https://archive.org/details/dictionaryofhymn02lond/page/{p}/mode/1up'


def julian_links(ref):
    out = []
    for m in re.finditer(r'p\.\s*(\d{1,4})\s*(i{1,2})?\b', ref or ''):
        lab = f'Julian p. {m.group(1)}' + (f' {m.group(2)}' if m.group(2) else '')
        if lab not in [x[0] for x in out]:
            out.append([lab, julian_url(m.group(1))])
    return out


# English
for r in rd('en_texts.csv'):
    tid = r['EN ID']
    basis = clean(r['DE link basis'])
    recheck = clean(r['German link re-check (QC 2026-11-13)'])
    parent = clean(r['Translated from (DE ID)'])
    flags = []
    up = basis.upper()
    if up.startswith(('TITLE', 'NOT A TRANSLATION', 'ENGLISH ORIGINAL', 'NOT A GERMAN TEXT')):
        flags.append('title' if up.startswith('TITLE') else 'notr')
        if not up.startswith('TITLE'):
            parent = ''
    if clean(r['First-line QC (2026-11-13)']).upper().startswith('NOT '):
        flags.append('nd')
    if clean(r['Duplicate of (EN ID)']):
        flags.append('dup:' + clean(r['Duplicate of (EN ID)']))
    pb = badge(recheck) if recheck.lower().startswith(('confirmed', 'kept', 'relinked')) and False else badge(basis)
    # Julian evidence tags: PR certain; SC/JV/KN probable
    if re.search(r'\bPR\b', basis) or basis.lower().startswith(('provisional de', 'new de')):
        pb = ''
    links = []
    if 'hymnary.org' in clean(r['hymnary URL']):   # Carver's new posts carry the post itself in this column
        links.append(['hymnary.org', clean(r['hymnary URL'])])
    if clean(r['Hymnoglypt post (Carver) URL']):
        links.append(['Hymnoglypt (Carver)', clean(r['Hymnoglypt post (Carver) URL'])])
    # Free Lutheran Chorale-Book (Neuendorf): the page URL sits at the end of the credit column (2026-12-07)
    m = re.search(r'https?://(?:www\.)?lutheranchoralebook\.com/\S+', r.get('Free Lutheran Chorale-Book (Neuendorf, 2026-11-10)', '') or '')
    if m:
        links.append(['Free Lutheran Chorale-Book', m.group(0).rstrip('.,;)')])
    links += julian_links(r['Julian'])
    if links:
        flags.append({'links': links})
    author = clean(r['Translator (standard)']) or ('' if clean(r['Translator standard basis (QC 2026-11-13)']).startswith('unreadable or not') else clean(r['Translator']))
    put(tid, 'en', r['English first line'], author, r['Meter (normalized)'], parent if parent else '', pb if parent else '', flags,
        '', basis + (' | re-check: ' + recheck if recheck else ''))
    add_detail(tid, 'English text (en_texts.csv)', row_fields(r))

# Danish / Norwegian / Swedish
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import writers
ENGL = {}   # 2026-12-26: text ID -> [[English first line, writer / translator, link, 'p' if probable, EN ID]]
for q in rd('scandinavian_english_links.csv'):
    if badge(q['Status']) == 'x' or not clean(q['English first line']):
        continue
    ENGL.setdefault(q['Danish text ID'], []).append([clean(q['English first line']), clean(q['Authors / translator (hymnary)']), clean(q['hymnary text URL']) or (clean(q['hymnary text']) if clean(q['hymnary text']).startswith('http') else ''),
        '' if clean(q['Status']).startswith('confirmed') else 'p', clean(q['EN ID (if in our English list)'])])

for r in rd('scandinavian_texts.csv'):
    tid = r['Text ID']
    lang = LANG.get((clean(r['Language']).split() or ['?'])[0], 'xx')
    parent = first_id(r['Translated from'])
    pb = badge(r['Link status'])
    nyn = clean(r['Nynorsk version of'])
    if nyn and first_id(nyn):
        parent = first_id(nyn)
        pb = 'c' if 'check' in nyn else ''
    if clean(r['Relation']).lower().startswith(('danish original', 'swedish original', 'latin original')) and not parent:
        pb = ''
    flags = []
    if clean(r['First-line QC (2026-11-13)']).upper().startswith('NOT '):
        flags.append('nd')
    same = first_id(r['Same text as (QC 2026-11-13)'])
    if same:
        flags.append('same:' + same)
    # 2026-12-22: spelling variants, for the search only
    vs = [re.sub(r'\([^)]*\)|\[[^\]]*\]', '', v).strip() for v in re.split(r'\s*[|;]\s*', clean(r.get('Spelling variants')))] + [clean(r.get('Danish first line (GGG, modern spelling)'))]
    vs = [v for v in dict.fromkeys(vs) if len(v) > 5 and v != clean(r['First line'])]
    if vs:
        flags.append('var:' + ' | '.join(vs))
    wname, wkind = writers.writer(r)   # 2026-12-23: the writer of an original, or of the older text behind a reworking
    if wname:
        flags.append('wr:' + wkind)
    ot = clean(r.get('Original title (as named in the source)')); om = re.match(r'translation of (\w+)', clean(r['Relation']))   # 2026-12-24: original not in the lists
    if ot and om and not parent:
        flags.append('orig:' + om.group(1) + '|' + ot)
    if ENGL.get(tid):   # 2026-12-26: English translations made from this very text (scandinavian_english_links.csv)
        flags.append({'en': ENGL[tid]})
    put(tid, lang, r['First line'], wname or r['Translator(s)'], r['Meter (normalized)'], parent, pb if parent else '', flags,
        '', ' | '.join(x for x in [clean(r['Relation']), clean(r['Link status']), clean(r['Source'])] if x))
    add_detail(tid, 'Scandinavian text (scandinavian_texts.csv)', row_fields(r))

# Finnish / Czech / Slovak / Polish / Spanish
for r in rd('other_language_texts.csv'):
    tid = r['Text ID']
    lang = LANG.get((clean(r['Language']).split() or ['?'])[0], 'xx')
    parent = first_id(r['Translated from'])
    st = clean(r['Link status'])
    pb = badge(st)
    if st.lower().startswith('confirmed'):
        pb = ''
    credit = clean(r['Author / translator credit (as in the source)'])
    # 2026-12-24: an original outside the lists (English, Latin, French ...) is named on the page
    ot = clean(r['Original title (as named in the source)']); om = re.match(r'translation of (\w+)', clean(r['Relation']))
    oflag = ['orig:' + om.group(1) + '|' + ot] if ot and om and not parent and not st.startswith('check') else []
    put(tid, lang, r['First line'], credit, '', parent, pb if parent else '', oflag, clean(r['Into the hymnal (year)']),
        ' | '.join(x for x in [clean(r['Relation']), st, clean(r['Basis'])] if x))
    add_detail(tid, 'Other-language text (other_language_texts.csv)', row_fields(r))

# drop parents that point nowhere
for t in texts.values():
    if t[5] and t[5] not in texts:
        t[7].append('parent?:' + t[5])
        t[5] = ''
        t[6] = ''

# ---------------------------------------------------------------- tunes
ARCH = {'1': '1508283124bsb11304498', '2': '1508284209bsb11304500', '3': '1508285990bsb11304501',
        '4': '1508286757bsb11304502', '5': '1508287113bsb11304503'}
ROMAN = {'1': 'I', '2': 'II', '3': 'III', '4': 'IV', '5': 'V'}
tunes = []
tune_ids = set()
TSP = {}   # 2026-12-17: Zahn no. -> [scan link of the cited page, leaf/page, check?]
if os.path.exists(os.path.join(CORE, 'zahn_tune_source_pages.csv')):
    for q in rd('zahn_tune_source_pages.csv'):
        TSP[q['Zahn no.']] = [q['Scan of the page (link)'], q['Leaf / page'], 1 if q['How the page was found'].endswith(': check') else 2 if q['How the page was found'].endswith(': probable') else 0]
for r in rd('zahn_tunes.csv'):
    no = clean(r['Zahn no.'])
    page = clean(r['Zahn page'])
    pc = clean(r['Page correction (QC2 r4 2026-11-15)'])
    if pc and re.match(r'\d+', pc):
        page = re.match(r'\d+', pc).group(0)
    vol = clean(r['Vol.'])
    comp = clean(r['Composer (corrected)']) or clean(r['Composer / attribution'])
    src = clean(r['Earliest source (corrected)']) or clean(r['First source (as cited by Zahn)'])
    yr = clean(r['Source year (corrected)']) or clean(r['Source year'])
    author = clean(r['Text author (corrected)']) or clean(r['Text author'])
    scan = f'https://archive.org/details/{ARCH[vol]}/page/{page}/mode/1up' if vol in ARCH and page.isdigit() else ''
    tunes.append([no, ROMAN.get(vol, vol), page, clean(r['Meter type']), clean(r['Syllable pattern']),
                  clean(r.get('Text incipit (corrected)')) or clean(r['Text incipit']), author, comp, src, yr, clean(r['Key signature']),
                  clean(r['Time signature']), clean(r['Melodic incipit']), clean(r['Confidence']),
                  clean(r['Intervals (semitones)']), clean(r['Same melody as (Zahn)']), scan,
                  clean(r['Duplicate of row']), clean(r['Bibl. no.']), clean(r['Bibl. link']), TSP.get(r['Zahn no.'], ''), clean(r.get('Opening: note lengths')), {'h': '', 'm': 'medium'}.get(clean(r.get('Lengths: confidence'))[:1], ''), clean(r.get('Same melody as (whole melodies compared, 2026-12-31)')), clean(r.get('Composer from the same melody under another number (2026-12-31)')), clean(r.get('Older source under another number (2026-12-31)'))])   # 20: scan of the cited page (2026-12-17); 21, 22: note lengths of the opening and how sure (2026-12-28); 23: same melody under another number, 24: its composer, 25: its older source (2026-12-31)   # 18, 19: Zahn vol. 6 source no. and how it was tied (2026-12-16)
    tune_ids.add(no)
    add_detail(no, 'Zahn tune (zahn_tunes.csv)', row_fields(r))


def tune_nos(s):
    return [x for x in re.split(r'[\s,;/]+', clean(s)) if x and x in tune_ids]


# ---------------------------------------------------------------- links
links = []
seen = {}
ev = []
evi = {}


def link(tid, no, rel, b, e=''):
    key = (tid, no, rel)
    if tid not in texts:
        return
    old = seen.get(key)
    if old is not None and not ('x' not in (b, old[3]) and 'pc'.find(b) < 'pc'.find(old[3]) if b else old[3] in ('p', 'c')):
        return
    e = clean(e)[:300]
    if e not in evi:
        evi[e] = len(ev)
        ev.append(e)
    if old is not None:   # 2026-12-31: the same link twice: the surer one is shown
        old[3:] = [b, evi[e]]
        return
    seen[key] = [tid, no, rel, b, evi[e]]
    links.append(seen[key])


for r in rd('zahn_text_tune_links.csv'):
    rel = 'own' if r['Relation'].startswith('written') else ('also' if r['Relation'].startswith('also') else 'supp')
    for no in tune_nos(r['Zahn no(s). in master']):
        link(r['Text ID'], no, rel, '', 'Zahn register (vol. V) p. ' + clean(r['Register page (Zahn vol. V)']) + '; tune in vol. ' + clean(r['Tune in Zahn vol.']) + ('; ' + clean(r['Register note']) if clean(r['Register note']) else ''))
    add_detail(r['Text ID'], 'Zahn register: text–tune link (zahn_text_tune_links.csv)', row_fields(r))

# 2026-12-26: second texts that Zahn prints under a melody (e.g. 8632 b), for German texts that are not in his register
for r in rd('de_texts_added.csv'):
    for no in tune_nos(r.get('Also sung to (Zahn no., 2026-12-26)', '')):
        link(r['Text ID'], no, 'also', '', clean(r['Note']))


def rel_of(s):
    s = clean(s).lower()
    if s.startswith('zahn: melody listed'):
        return 'struct'
    if s.startswith('zahn: melody the source text is also'):
        return 'structalso'
    if 'own melody' in s:
        return 'own'
    if s.startswith('printed with'):
        return 'printed'
    if s.startswith(('sung to', 'named as tune', 'melody named', 'also sung')):
        return 'sung'
    return 'sung'


for name, idc, stc, label in [('en_tune_links.csv', 'EN ID', 'Source', 'English–tune link (en_tune_links.csv)'),
                              ('scandinavian_tune_links.csv', 'Text ID', 'Status', 'Scandinavian–tune link (scandinavian_tune_links.csv)'),
                              ('other_language_tune_links.csv', 'Text ID', 'Status', 'Other-language–tune link (other_language_tune_links.csv)')]:
    for r in rd(name):
        rel = rel_of(r['Relation'])
        st = clean(r.get(stc, ''))
        b = badge(st)
        if name == 'en_tune_links.csv':
            b = '' if rel.startswith('struct') else badge(st)
        if rel.startswith('struct') and b == '':
            pass
        if clean(r['Relation']).startswith('REJECTED'):   # 2026-12-27: a link found wrong stays in the table, not on the pages
            add_detail(r[idc], label, row_fields(r)); continue
        nos = tune_nos(r['Zahn no.'])
        vf = tune_nos(r.get('Variant family (chosen by incipit)', ''))
        e = ' | '.join(x for x in [clean(r['Relation']), clean(r.get('Source', '')), clean(r.get('Evidence', '')),
                                    clean(r.get('Status', '')), ('via ' + clean(r['Via DE ID'])) if clean(r.get('Via DE ID', '')) else '',
                                    (clean(r.get('Hymnal', '')) + ' ' + clean(r.get('Number', ''))).strip()] if x)
        for no in nos:
            link(r[idc], no, rel, b, e)
        for no in vf:
            link(r[idc], no, 'variant', b, 'variant family chosen by incipit | ' + e)
        add_detail(r[idc], label, row_fields(r))

# 2026-12-24: tune names and melody credits in the Nordic hymnals that lead to one Zahn tune ('Tune resolved'); always shown as probable, and only
# where the text has no link to that tune (or a variant letter of it) from better evidence
_have = collections.defaultdict(set)
for l in links:
    if l[3] != 'x': _have[l[0]].add(re.sub(r'[a-z]+$', '', l[1]))
_nadd = 0
for r in rd('scandinavian_appearances.csv'):
    for no, how in re.findall(r'Zahn (\d+[a-z]*) \(([^)]*)', clean(r['Tune resolved (index v2 / Zahn, 2026-12-09)'])):
        for tid in re.findall(r'[A-Z]{2}-\d{4,5}', clean(r['Text ID(s)'])):
            if no in tune_ids and re.sub(r'[a-z]+$', '', no) not in _have[tid]:
                n0 = len(links)
                link(tid, no, 'sung', 'p', 'tune named in ' + clean(r['Hymnal']) + ' no. ' + clean(r['Number']) + ': ' + clean(r['Tune name'])[:80] + ' | ' + how[:120])
                _nadd += len(links) - n0
print('links from tune names in Nordic hymnals', _nadd)

# ---------------------------------------------------------------- appearances + hymnals
HYMNALS = {
    # code: (full title, year, place and publisher, language, kind). Titles and imprints of the hymnary.org hymnals
    # checked on their hymnary.org hymnal pages 2026-11-20 (hymnary codes in brackets where ours is shortened).
    'WH': ("Walther's Hymnal", '2012', 'St. Louis: Concordia Publishing House (tr. and ed. Matthew Carver)', 'en', 'hymnal'),  # 2026-12-27, DATA v272
    'TLH': ('The Lutheran Hymnal', '1941', 'St. Louis: Concordia Publishing House [hymnary LH1941]', 'en', 'hymnal'),
    'LW': ('Lutheran Worship', '1982', 'St. Louis: Concordia Publishing House [hymnary LW1982]', 'en', 'hymnal'),
    'ELH': ('Evangelical Lutheran Hymnary', '1996', 'St. Louis: MorningStar Music Publishers [hymnary ELH1996]', 'en', 'hymnal'),
    'LSB': ('Lutheran Service Book', '2006', 'St. Louis: Concordia Publishing House [hymnary LSB2006]', 'en', 'hymnal'),
    "CW'93": ('Christian Worship: A Lutheran Hymnal', '1993', 'Milwaukee: Northwestern Publishing House [hymnary CWLH1993]', 'en', 'hymnal'),
    "CW'21": ('Christian Worship: Hymnal', '2021', 'Milwaukee: Northwestern Publishing House [hymnary CWH2021]', 'en', 'hymnal'),
    'LBW': ('Lutheran Book of Worship', '1978', 'Minneapolis: Augsburg Publishing House; Philadelphia: Board of Publication, Lutheran Church in America [hymnary LBoW1978]', 'en', 'hymnal'),
    'WOV': ('With One Voice', '1995', 'Minneapolis: Augsburg Fortress [hymnary WOV]', 'en', 'hymnal'),
    'CWS': ('Christian Worship: Supplement', '2008', 'Milwaukee: Northwestern Publishing House [hymnary CWS2008]', 'en', 'hymnal'),
    "HS'98": ('Hymnal Supplement 98', '1998', 'St. Louis: Concordia Publishing House [hymnary HS1998]', 'en', 'hymnal'),
    'ELHB': ('Evangelical Lutheran Hymn-Book', '1912', 'St. Louis: Concordia Publishing House [hymnary ELHB1912]', 'en', 'hymnal'),
    'LHy1913': ('The Lutheran Hymnary', '1913', 'Minneapolis: Augsburg Publishing House [hymnary LHPN1913]', 'en', 'hymnal'),
    'HOoS1901': ('Hymnal and Order of Service for Churches and Sunday-Schools', '1901', 'Rock Island, Ill.: Lutheran Augustana Book Concern', 'en', 'hymnal'),
    'HOoS1926': ('The Hymnal and Order of Service', '1926', 'Rock Island, Ill.: Augustana Book Concern', 'en', 'hymnal'),
    'HCH1927': ('Hymnal for Church and Home', '1927', 'Blair, Neb.: Danish Lutheran Publishing House [hymnary HCH11927]', 'en', 'hymnal'),
    'HFCH1928': ('Hymnal for Church and Home, 2nd ed.', '1928', 'Blair, Neb.: Danish Lutheran Publishing House', 'en', 'hymnal'),
    'HCH1949': ('Hymnal for Church and Home, 4th ed.', '1949', 'Blair, Neb.: Lutheran Publishing House [hymnary HCH41949]', 'en', 'hymnal'),
    'AEHT1920': ('The Annex: Evangelical Hymns Translated and Original, 2nd ed.', '1920', 'Blair, Neb.: Danish Lutheran Publishing House', 'en', 'hymnal'),
    'CBfE1863': ('The Chorale Book for England', '1863', 'London: Longman, Green, Longman, Roberts, and Green (tr. Catherine Winkworth)', 'en', 'hymnal'),
    'Bacon1883': ('The Hymns of Martin Luther, Set to Their Original Melodies', '1883', 'New York: Charles Scribner\'s Sons (ed. Leonard Woolsey Bacon and Nathan H. Allen)', 'en', 'hymnal'),
    'LGHS1856': ('Lyra Germanica: Hymns for the Sundays and Chief Festivals of the Christian Year', '1856', 'New York: Thomas N. Stanford (tr. Catherine Winkworth)', 'en', 'collection'),
    'LG1881': ('Lyra Germanica, new edition', '1881', 'London: Longmans, Green, and Co. (tr. Catherine Winkworth)', 'en', 'collection'),
    'HLLT1884': ('Hymns from the Land of Luther', '1884', 'London: T. Nelson and Sons (tr. Jane Borthwick and Sarah Findlater)', 'en', 'collection'),
    'PGSS1867': ("Paul Gerhardt's Spiritual Songs", '1867', 'London: Alexander Strahan (tr. John Kelly)', 'en', 'collection'),
    'PGTG1756': ('Psalmodia Germanica, or The German Psalmody, 2nd ed.', '1732', 'London: G. Smith (tr. John Christian Jacobi)', 'en', 'collection'),
    'Julian': ('A Dictionary of Hymnology, 2nd ed.', '1907', 'London: John Murray (ed. John Julian)', 'en', 'reference'),
    'Hymnoglypt': ('Hymnoglypt (blog of Matthew Carver)', '', 'matthaeusglyptes.blogspot.com; posts read up to 2026-11-12', 'en', 'reference'),
    'Pontoppidan 1740': ('Pontoppidan, Den nye Psalme-Bog', '1740', 'Copenhagen (ed. Erik Pontoppidan)', 'da', 'hymnal'),
    'Thomissøn 1569': ('Thomissøn, Den danske Psalmebog', '1569', 'Copenhagen: Lorentz Benedicht (ed. Hans Thomissøn); numbered by part and hymn', 'da', 'hymnal'),
    'Kingo 1699': ('Kingo, Gradual: En ny almindelig Kirke-Salmebog', '1699', 'Odense (ed. Thomas Kingo); the book has no hymn numbers, so the numbers here are its pages', 'da', 'hymnal'),
    'Guldberg 1778': ('Guldberg, Psalme-Bog, eller En Samling af gamle og nye Psalmer', '1778', 'Copenhagen (ed. Ove Guldberg and Ludvig Harboe); listed from the 1779 printing', 'da', 'hymnal'),
    'DDS2002': ('Den Danske Salmebog', '2002', 'Copenhagen: Det Kgl. Vajsenhus\' Forlag (data: salmer dataset, Lasse Hjorth Madsen)', 'da', 'hymnal'),
    'Landstad 1869': ('Landstad, Kirkesalmebog', '1869', 'Kristiania (ed. M. B. Landstad), the hymnal of the Church of Norway; pages linked in the edition with music of 1893, which keeps the numbers', 'no', 'hymnal'),
    'K1893': ('Kirkesalmebog: efter offentlig foranstaltning', '1893', 'Bergen: Ed. B. Giertsen', 'no', 'hymnal'),
    'MBLK1897': ('M. B. Landstads Kirkesalmebog og "Nokre Salmar" ved E. Blix', '1897', 'Norsk Salmebog-Samlag', 'no', 'hymnal'),
    'PSNE1890': ('Psalmebog, udgiven af Synoden for den norske evangelisk-lutherske Kirke i Amerika, 2nd ed.', '1890', 'Decorah, Iowa: Synodens Forlag', 'no', 'hymnal'),
    'SLKA1919': ('Salmebog for Lutherske Kristne i Amerika', '1919', 'Minneapolis: Den Forenede Kirkes Forlag', 'no', 'hymnal'),
    'Belsheim, 150 Salmer (1876)': ('Belsheim, 150 Salmer', '1876', '', 'no', 'hymnal'),
    'NoS1985': ('Norsk salmebok', '1985', 'Oslo: Verbum', 'no', 'hymnal'),
    'N13': ('Norsk salmebok', '2013', 'Church of Norway', 'no', 'hymnal'),
    'DSPB1885': ('Svenska Psalm-Boken af år 1819, förenad med Koral-bok och Svenska messan', '1892', 'Chicago: Engberg-Holmberg Publishing Co.', 'sv', 'hymnal'),
    'Virsikirja 1986': ('Suomen evankelis-luterilaisen kirkon virsikirja', '1986', 'Finnish hymnal, approved 1986', 'fi', 'hymnal'),
    'Vanha virsikirja 1701': ('Vanha virsikirja', '1701', 'the old Finnish hymnal', 'fi', 'hymnal'),
    'CSPD1952 (Cithara Sanctorum – Písně duchovní)': ('Cithara Sanctorum – Písně duchovní', '1952', 'edition of 1952 [hymnary CSPD1952]', 'cs', 'hymnal'),
    'Evangelický zpěvník 2021 (EZ21, ČCE)': ('Evangelický zpěvník (Českobratrská církev evangelická)', '2021', 'Prague: ČCE', 'cs', 'hymnal'),
    'Evanjelický spevník': ('Evanjelický spevník (ECAV na Slovensku)', '1992', 'text edition (owner\'s copy)', 'sk', 'hymnal'),
    # 2026-12-14 (DATA v196–v198), from the scans in Seth's shared folder:
    'Heczko Kancjonał (Cieszyn, 16th ed. [1914?])': ('Kancjonał czyli Śpiewnik dla chrześcijan ewangelickich (Heczko)', '1914', 'Cieszyn, 16th edition [1914?]; first ed. 1865', 'pl', 'hymnal'),
    'Bretkūnas, Giesmes Duchaunas (Königsberg 1589)': ('Giesmes Duchaunas (Jonas Bretkūnas)', '1589', 'Königsberg: Georg Osterberger; ed. G. Michelini, Vilnius 2001', 'lt', 'hymnal'),
    'Sálmabók 1886 (1899 printing)': ('Sálmabók til kirkju- og heimasöngs', '1886', 'Reykjavík; 1899 printing', 'is', 'hymnal'),   # 2026-12-15 (DATA v202)
    'Tuksiautit (Moravian Greenlandic hymnal, Gnadau 1818)': ('Tuksiautit attuagækset illageennut innuit nunænnetunnut (Moravian Greenlandic hymnal)', '1818', 'Gnadau', 'kl', 'hymnal'),
}
appear = []
hcount = collections.Counter()
hlang = {}
for name, idc, titlec, langdef in [('hymnal_appearances.csv', 'EN ID', 'Title', 'en'),
                                   ('scandinavian_appearances.csv', 'Text ID(s)', 'First line', None),
                                   ('other_language_appearances.csv', 'Text ID(s)', 'First line', None)]:
    for r in rd(name):
        h = clean(r['Hymnal'])
        zt = ' '.join(tune_nos(r.get('Zahn tune', '')))
        tm = clean(r.get('Tune match', ''))
        for tid in ID_RE.findall(r[idc]):
            if tid in texts:
                jl = julian_links(r['Number']) if h == 'Julian' else []
                # 2026-12-16 (DATA v204): a scan-page link of the row ('Scan page (link, <date>) URL') shows as the number's "(scan)" link
                sc = next((clean(v) for k, v in r.items() if re.match(r'Scan page \(link, \d{4}-\d{2}-\d{2}\) URL$', k) and clean(v)), '')
                appear.append([tid, h, clean(r['Number']), clean(r[titlec]), zt, clean(r.get('Tune name', '')),
                               'c' if 'check' in tm.lower() or 'differs' in tm.lower() else '', jl[0][1] if jl else sc])
                hcount[h] += 1
                hlang.setdefault(h, collections.Counter())[texts[tid][1]] += 1
hymnals = []
for h, n in sorted(hcount.items(), key=lambda x: x[0].lower()):
    title, year, pub, lang, kind = HYMNALS.get(h, (h, '', '', hlang[h].most_common(1)[0][0], 'hymnal'))
    hymnals.append({'code': h, 'slug': slug(h), 'name': title + (f' ({year})' if year else ''), 'title': title, 'year': year,
                    'pub': pub, 'lang': lang, 'kind': kind, 'n': n, 'named': h in HYMNALS})

# ---------------------------------------------------------------- tune names (hymnary) -> Zahn
tunenames = collections.defaultdict(list)
for r in rd('tune_names_to_zahn.csv'):
    st = clean(r['Status'])
    if st.startswith('no Zahn'):
        continue
    for no in tune_nos(r['Zahn no.']):
        tunenames[no].append([clean(r['Tune name (hymnary)']), 'c' if 'check' in st else ''])

# ---------------------------------------------------------------- people (cleaned and merged: people_clean.py)
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import people_clean
entries = [(t[3], 't', t[0]) for t in texts.values() if t[1] not in ('fi', 'cs', 'sk', 'pl', 'es', 'is', 'fo', 'lt', 'kl') and 'nd' not in t[7] and t[3] and t[3] not in writers.APART]
entries += [(tu[7], 'm', tu[0]) for tu in tunes if tu[7]]
plist, rejected_credits, _ = people_clean.build(entries)
import authority
_n_before = len(plist)
plist, _auth_used, _auth_missing = authority.apply(plist)
print(f'people: {_n_before} entries -> {len(plist)} after authority list ({len(_auth_used)} authority persons)')
if _auth_missing: print('authority forms not found in index:', _auth_missing)
for _n, _s in writers.APART.items():
    _t = sorted(t[0] for t in texts.values() if t[3] == _n)
    if _t:
        plist.append({'name': _n, 'sort': _s, 'letter': _s[0].lower(), 't': _t, 'm': [], 'variants': []})
# 2026-12-23: the 17th-century composer Martin Schneider (Geistliche Lieder, 1667) is not Martin Gotthard Schneider (1930-2017)
for p in [p for p in plist if p.get('auth') == 'schneider-mg']:
    plist.append({'name': 'Martin Schneider', 'sort': 'Schneider, Martin', 'letter': 's', 't': [], 'm': p['m'], 'variants': [v for v in p['variants'] if 'Gotthard' not in v]})
    p['m'], p['variants'] = [], [v for v in p['variants'] if 'Gotthard' in v]
import outlinks
print('people with Wikidata links:', outlinks.people(plist))
cnt = collections.Counter()
for p in sorted(plist, key=lambda p: -(len(p['t']) + len(p['m']))):
    base = slug(p['name'])
    cnt[base] += 1
    p['slug'] = base if cnt[base] == 1 else f'{base}-{cnt[base]}'
import people_same                      # 2026-12-23: one person under several spellings
plist, _n_same, _same_missing = people_same.apply(plist)
print(f'people joined by hand: {_n_same}; addresses not found: {_same_missing}')
import people_full                      # 2026-12-28: shortened names of German writers written out
plist, _n_full, _n_join, _full_missing = people_full.apply(plist, slug)
print(f'names in full: {_n_full}; entries joined: {_n_join}; addresses not found: {_full_missing}')
import people_tunes                     # 2026-12-31: composers' tunes: credits the program could not read, and tunes from the same melody under another number
_nh, _nd, _tm = people_tunes.apply(plist, tunes)
print(f"composers' pages: {_nh} tunes added by hand, {_nd} from the same melody; no page for: {_tm}")
plist.sort(key=lambda p: slug(p['sort']))
with open(os.path.join(OUT, '..', 'build', 'people_rejected.tsv') if os.path.isdir(os.path.join(OUT, '..', 'build')) else os.devnull, 'w', encoding='utf-8') as f:
    f.write('credit as printed\tcount\n' + ''.join(f'{k}\t{v}\n' for k, v in rejected_credits.most_common()))

# ---------------------------------------------------------------- own or borrowed tune (2026-11-23)
# Zahn prints each tune under the text it first appeared with. For a Zahn-register link (own / supplement), l[5] = 1 when
# that heading is this text (the tune first appeared with it: its own tune), 0 when the heading is another text (the hymn
# borrowed an older tune), '' when the register's first line is too short to tell. Other links get ''.
def _words(s):
    s = ''.join(c for c in unicodedata.normalize('NFKD', (s or '').lower()) if not unicodedata.combining(c))
    s = s.replace('th', 't').replace('y', 'i').replace('ß', 'ss')
    return re.sub(r'\[[^\]]*\]|\([^)]*\)', ' ', s)
def _key(s):
    return re.sub(r'[^a-z ]', '', _words(s)).split()
_tune_head = {u[0]: u[5] for u in tunes}
_nat = collections.Counter()
for l in links:
    v = ''
    if l[2] in ('own', 'supp') and l[1] in _tune_head:
        a, b = _key(texts[l[0]][2]), _key(_tune_head[l[1]])
        k = min(len(a), len(b), 4)
        if k >= 2 and len(a) >= 2:
            v = 1 if (a[:k] == b[:k] or difflib.SequenceMatcher(None, ' '.join(a[:k]), ' '.join(b[:k])).ratio() >= 0.85
                      or (k >= 3 and a[1:k] == b[1:k])) else 0
    l.append(v)
    _nat[(l[2], v)] += 1
print('own/borrowed:', dict(_nat))

# ---------------------------------------------------------------- public-domain guidance (2026-11-22)
# t[10] = pd | pd70 | cr | '' (unknown), t[11] = reason. Guidance only, not legal advice.
#   pd   printed in a book before 1931 (US public domain), hymnary says Public Domain, or every credited person died by 1930
#   pd70 every credited person died 1931-1955 and no printing before 1931 found: public domain where the term is life + 70; check the US
#   cr   hymnary gives a copyright notice, or a credited person died 1956 or later (or was born 1900 or later)
_hy_year = {h['code']: int(h['year']) for h in hymnals if str(h.get('year') or '').isdigit()}
_first_print = {}
for a in appear:
    y = _hy_year.get(a[1])
    if y and (a[0] not in _first_print or y < _first_print[a[0]][0]):
        _first_print[a[0]] = (y, a[1])
_persons = collections.defaultdict(list)
for p in plist:
    for tid in p['t']:
        _persons[tid].append(p)
# 2026-12-23: the year of a German text of Zahn's register. A melody's year counts only where Zahn prints the melody under this very text
# (own tune, heading agrees) and the writer was alive; a borrowed or older tune says nothing about the text. Otherwise the latest the text can be:
# the writer's death, Schrader's hymnal of 1731, or the first dated translation. All shown as "by 1738".
# Genevan and other foreign psalm tunes are older than the German words Zahn prints under them: no evidence for the text.
_foreign = re.compile(r'Gen[eè]v|Genf|Franz(ös)?\.? ?Ps|Französ|Crespin|Lausanne|Bourgeo|Souterl|Lyon', re.I)
_tyear = {u[0]: int(m.group()) for u in tunes if not _foreign.search(str(u[8] or '')) for m in [re.search(r'1[3-9]\d\d', str(u[9] or ''))] if m}
_owny = collections.defaultdict(list)
for l in links:
    if l[2] == 'own' and l[1] in _tyear and (l[5] == 1 or (l[5] == '' and _key(_tune_head[l[1]].strip('[] '))[:4] == _key(texts[l[0]][2])[:4])):
        _owny[l[0]].append(_tyear[l[1]])
# 2026-12-24: the year of the Nordic and other translations: 'Year (2026-12-09)' ("written" and "first published" are the year itself, the rest is
# the latest it can be, "by 1740"), or the oldest dated hymnal here that has the text, whichever is earlier. Only years up to 1930.
def _hint(v):
    return int(v) if re.fullmatch(r'1[4-9]\d\d', str(v or '')) else None
_hyy = {h['code']: _hint(h['year']) for h in hymnals}
_print = {}
for a in appear:
    y = _hyy.get(a[1])
    if y and y <= 1930 and y < _print.get(a[0], 9999): _print[a[0]] = y
# A year before the writer could write (born + 12) belongs to an older hymn with the same first line, or to the text the writer revised: left out.
def _young(tid):
    b = [_hint(p.get('born')) for p in _persons.get(tid, [])]
    return min(b) + 12 if b and all(b) else 0
_ownyear = set()
_nyr = collections.Counter()
for f in ('scandinavian_texts.csv', 'other_language_texts.csv'):
    for r in rd(f):
        t = texts.get(r['Text ID'])
        if not t: continue
        k = clean(r.get('Year kind (2026-12-09)')); m = re.search(r'\b1[4-9]\d\d\b', clean(r.get('Year (2026-12-09)')))
        y = int(m.group()) if m and not k.startswith('mentioned') else None
        c = [(_hint(t[8]), 0 if _hint(t[8]) and 'yb' not in t[7] and t[1] == 'is' else 1)] if _hint(t[8]) else []
        if y: c.append((y, 0 if k in ('written', 'first published') else 1))
        for col, cy in (('Thomissøn 1569 (2026-12-10)', 1569), ('Jespersen 1573 (2026-12-10)', 1573), ('Vanha virsikirja 1701 no.', 1701), ('Koralpsalmboken 1697, scan page (link, 2026-12-16)', 1697)):
            v = clean(r.get(col))
            if v and not re.search(r'check|\bnot\b|\?', v): c.append((cy, 1))
        if t[0] in _print: c.append((_print[t[0]], 1))
        c = [x for x in c if _young(t[0]) <= x[0] <= 1930]
        if c:
            y, by = min(c); t[8] = str(y); t[7] = [f for f in t[7] if f != 'yb'] + (['yb'] if by else []); _nyr[t[1], 'by' if by else 'year'] += 1
            _ownyear.add(t[0])
        else: t[8] = ''; t[7] = [f for f in t[7] if f != 'yb']
print('years of the Nordic and other texts:', dict(_nyr))
# An original is at least as old as its translations ('check' links left out); also over several steps (German -> Danish -> Norwegian).
_kids = collections.defaultdict(list)
def _bound(tid, seen=()):
    t = texts[tid]; y = [_hint(t[8]) or _print.get(tid) or 9999] if tid[:2] != 'DE' else [9999]
    if tid not in seen: y += [_bound(k, seen + (tid,)) for k in _ch.get(tid, [])]
    return min(y)
_ch = collections.defaultdict(list)
for t in texts.values():
    if t[5] and t[6] != 'c' and not any(str(f).startswith(('dup:', 'nd')) for f in t[7]): _ch[t[5]].append(t[0])
for tid, ks in _ch.items():
    ys = [y for y in (_bound(k) for k in ks) if y <= (1900 if tid[:2] == 'DE' else 1930)]
    if ys: _kids[tid] = ys
_late = []
for tid, ys in _kids.items():   # originals and in-between texts that are not German
    t = texts[tid]; y = _hint(t[8])
    if tid[:2] in ('DE', 'EN'): continue
    if y and 'yb' not in t[7] and y > min(ys): _late.append((tid, y, min(ys)))
    elif not y or y > min(ys): t[8] = str(min(ys)); t[7] = [f for f in t[7] if f != 'yb'] + ['yb']
_yk = collections.Counter(); _dbasis = {}
_zahn_ids = set()
for r in rd('zahn_texts.csv'):
    tid = r['Text ID']; t = texts.get(tid)
    if not t:
        continue
    _zahn_ids.add(tid)
    ps = _persons.get(tid, [])
    num = lambda v: int(v) if re.fullmatch(r'\d{4}', str(v or '')) else None
    born = [num(p.get('born')) for p in ps]
    died = [num(p.get('died')) for p in ps]
    if not any(died) and len(ps) <= 1:
        m = re.search(r'\bd\. (1\d{3})', t[3]); died = [int(m.group(1))] if m else died
    sure = not re.search(r'\?|\b(nach|after|asc|alt|altered|rework|bearb|umgearb)', t[3], re.I)
    c = []
    ys = [y for y in _owny.get(tid, []) if not (sure and born and all(born) and y < min(born) + 12)]
    if ys: c.append((min(ys), 'melody printed with it'))
    if sure and died and all(died): c.append((max(died), "writer's death"))
    sch = clean(r.get('Schrader 1731 (2026-12-22)'))
    if sch and 'check' not in sch.lower() and 1731 >= _young(tid): c.append((1731, 'Schrader 1731'))
    pb = num(r.get('Printed in a dated book by (year, 2026-12-23)'))
    if pb and not (sure and born and all(born) and pb < min(born) + 12): c.append((pb, 'dated book named by Zahn or Fischer'))
    if _kids.get(tid): c.append((min(_kids[tid]), 'first dated translation'))
    y = min(c) if c else ('', 'none')
    t[8] = str(y[0]); _yk[y[1]] += 1; _dbasis[tid] = y[1]
    if c: t[7] = [f for f in t[7] if f != 'yb'] + ['yb']
# 2026-12-24: the same for the German texts added by the project: the writer's death and the first dated translation, where that is earlier
for r in rd('de_texts_added.csv'):
    tid = r['Text ID']; t = texts.get(tid)
    if not t: continue
    y = _hint(t[8]); c = []
    if y and y < _young(tid):
        m = re.search(r'(?<![–-])\b1[5-9]\d\d\b(?!\s*[–-])', t[3]); y = int(m.group()) if m and int(m.group()) >= _young(tid) else None
        t[8] = str(y or ''); t[7] = [f for f in t[7] if f != 'yb']; _yk['added: year of an older hymn left out'] += 1
    if y and 'yb' not in t[7]:
        if _kids.get(tid) and min(_kids[tid]) < y: _late.append((tid, y, min(_kids[tid])))
        continue
    ps = _persons.get(tid, []); died = [_hint(p.get('died')) for p in ps]
    if ps and all(died) and tid not in ('DE-05933',) and not re.search(r'\?|\b(anon|nach|after|asc|attr|alt|altered|bearb)', t[3], re.I): c.append((max(died), "writer's death"))
    if _kids.get(tid): c.append((min(_kids[tid]), 'first dated translation'))
    if c and (not y or min(c)[0] < y):
        t[8] = str(min(c)[0]); t[7] = [f for f in t[7] if f != 'yb'] + ['yb']; _yk['added: ' + min(c)[1]] += 1; _dbasis[tid] = min(c)[1]
print('translation older than the year given for its original:', _late)
print('years of the German texts:', dict(_yk))
if os.environ.get('YEAR_BASIS'): json.dump(_dbasis, open(os.environ['YEAR_BASIS'], 'w'))  # which evidence each year rests on
_copyright = {}
for r in rd('en_texts.csv'):
    col = next((c for c in r if c.startswith('Copyright (hymnary')), None)
    if col and r[col].strip():
        _copyright[r['EN ID']] = r[col].strip()
def _yr(v):
    return int(v) if str(v or '').isdigit() else None
for tid, t in texts.items():
    fp = _first_print.get(tid)
    ty = _yr(t[8])
    cpr = _copyright.get(tid, '')
    ps = _persons.get(tid, [])
    deaths = [_yr(p.get('died')) for p in ps]
    if any(p.get('auth') in ('carver', 'neuendorf') for p in ps):   # living translators
        deaths = [d if p.get('auth') not in ('carver', 'neuendorf') else 9999 for d, p in zip(deaths, ps)]
    births = [_yr(p.get('born')) for p in ps]
    code, why = '', ''
    if t[1] == 'en' and ps and all(p.get('auth') in ('carver', 'neuendorf') for p in ps):   # 2026-12-26: never public domain, whatever the year of the German or of an older translation
        code, why = 'cr', 'the translator is living'
    elif ty and ty < 1931:
        code, why = 'pd', (f'known by {ty}' if 'yb' in t[7] else f'first printed {ty}')
    elif fp and fp[0] < 1931:
        code, why = 'pd', f'printed in {fp[1]} ({fp[0]})'
    elif 'public domain' in cpr.lower() and '©' not in cpr:
        code, why = 'pd', 'hymnary.org: Public Domain'
    elif '©' in cpr or 'permission' in cpr.lower():
        code, why = 'cr', 'hymnary.org: ' + cpr[:120]
    elif ps and all(d and d <= 1930 for d in deaths):
        code, why = 'pd', 'all credited persons died by ' + str(max(deaths))
    elif any((d and d >= 1956) or (not d and b and b >= 1900) for d, b in zip(deaths, births)):
        code, why = 'cr', 'a credited person died 1956 or later, or is living'
    elif ps and all(d and d <= 1955 for d in deaths):
        code, why = 'pd70', 'all credited persons died by ' + str(max(deaths)) + '; first printing found is 1931 or later'
    if not code and tid in _zahn_ids:
        code, why = 'pd', "in Zahn's register (1892)"
    if code == 'pd' and '©' in cpr:
        why += '; hymnary.org gives a copyright notice for a later version: ' + cpr[:100]
    t[10:] = [code, why]
# 2026-12-24: English texts: the oldest dated book here that has them (up to 1930), after the guidance so that it stays as it was
for t in texts.values():
    if t[1] == 'en' and not t[8] and t[0] in _print and _print[t[0]] >= _young(t[0]): t[8] = str(_print[t[0]]); t[7] = t[7] + ['yb']
# 2026-12-26: the year of the English translation itself, where Julian or the translator's own book gives it (it had been shown as "by 1907", the year of
# Julian's dictionary). Julian's years are read from a scan and can belong to a German book named beside the translation, so: not before 1720 unless it is
# Coverdale (1539) or the Gude and Godlie Ballatis (1567/68); never before the translator was 15; not when a German hymnal stands with it; for a
# nameless translation before 1840 only with an English book named.
_GER = re.compile(r'G\. ?B|Unv|Uhv|Geistr|Praxis|Sammlung|Gedichte|Kirchengeseng|Enchir|Gebet|Nachlese|YACHLESE|Freyling|L\. ?S\b', re.I)
_ENG = re.compile(r'Moravian|H\. ?B|Hy[sl]|Ps\.|Coll|Hymn|Mag|Treas|Suppl|Lyra|Songs|Psal|Appendix', re.I)
# working years of the translators met most often: a year outside them belongs to another book named in the same entry
_WORK = {'Winkworth': (1853, 1878), 'Massie': (1850, 1887), 'Frances E. Cox': (1838, 1897), 'Borthwick': (1846, 1897), 'Findlater': (1850, 1886), 'John Kelly': (1866, 1904),
         'Warner': (1855, 1915), 'Dunn': (1857, 1900), 'Russell': (1840, 1874), 'Woodward': (1890, 1934), 'Jacobi': (1720, 1750), 'Fry': (1845, 1868), 'Okel': (1740, 1794), 'Rimbach': (1895, 1941)}
_neny = 0
for r in rd('en_texts.csv'):
    t = texts.get(r['EN ID']); y = _hint(r['Year (2026-12-09)']); src = r['Year source (2026-12-09)']
    if not t or not y or y > 1930 or clean(r['Year kind (2026-12-09)']) != 'first published': continue
    ref = clean(r['Julian']); who = clean(r['Translator (standard)'])
    m = re.findall(r'\(([^()]*?%d)\)' % y, ref); at = m[0] if m else ''
    if y < 1720 and not (y == 1539 and 'Coverdale' in who) and not (y in (1567, 1568) and re.search(r'Ball', ref + src)): continue
    if y >= 1720 and _GER.search(at) and not _ENG.search(at.replace('G. B', '')): continue
    if not who and 1720 <= y < 1840 and not _ENG.search(at): continue
    if any(n in who and not a <= y <= z for n, (a, z) in _WORK.items()): continue
    b = [_hint(p.get('born')) for p in _persons.get(t[0], [])]
    if any(x and y < x + 15 for x in b): continue
    pa = texts.get(t[5]); py = _hint(pa[8]) if pa else None
    if py and y < py and 'yb' not in pa[7]: continue
    if t[8] and int(t[8]) <= y: continue
    t[8] = str(y); t[7] = [f for f in t[7] if f != 'yb']; _neny += 1
print('English texts dated by their own first printing:', _neny)
_pdc = collections.Counter(t[10] for t in texts.values())
print('public domain guidance:', dict(_pdc))

# ---------------------------------------------------------------- write


def dump(name, obj, lines=False):
    path = os.path.join(OUT, name)
    with open(path, 'w', encoding='utf-8') as f:
        if lines and isinstance(obj, list):
            f.write('[\n' + ',\n'.join(json.dumps(x, ensure_ascii=False, separators=(',', ':')) for x in obj) + '\n]\n')
        else:
            json.dump(obj, f, ensure_ascii=False, separators=(',', ':'))
    return os.path.getsize(path)


print('texts with Wikidata links:', outlinks.texts(texts))
tunelinks = outlinks.tunes(tunenames, {tu[0] for tu in tunes})
import settings_pages   # 2026-12-14: pages of public-domain chorale books that print the tune
for no, pg in settings_pages.pages(REL, {tu[0] for tu in tunes}).items():
    tunelinks.setdefault(no, {})['pg'] = pg
print('tunes with chorale-book pages:', sum(1 for v in tunelinks.values() if 'pg' in v))
print('tunes with Bach settings:', sum(1 for v in tunelinks.values() if 'bwv' in v), '; tunes with Wikidata links:', sum(1 for v in tunelinks.values() if 'x' in v))
for r in csv.DictReader(open(os.path.join(REL, 'data/sources/cyber_hymnal_tunes.csv'), encoding='utf-8-sig')) if os.path.exists(os.path.join(REL, 'data/sources/cyber_hymnal_tunes.csv')) else []:   # 2026-12-28: the same tune in the Cyber Hymnal, with its MIDI file on this site (midi/) if marked public domain
    tunelinks.setdefault(r['Zahn no.'], {}).setdefault('ch', []).append([r['Tune name (Cyber Hymnal)'], r.get('MIDI file on this site') or '', 1 if r['Match'] == 'other form' else 0])
print('tunes with a Cyber Hymnal MIDI link:', sum(1 for v in tunelinks.values() if 'ch' in v))
sizes = {}
sizes['texts.json'] = dump('texts.json', sorted(texts.values()), True)
sizes['tunes.json'] = dump('tunes.json', tunes, True)
sizes['links.json'] = dump('links.json', links, True)
sizes['evidence.json'] = dump('evidence.json', ev, True)
sizes['appear.json'] = dump('appear.json', appear, True)
sizes['hymnals.json'] = dump('hymnals.json', hymnals, True)
sizes['tunenames.json'] = dump('tunenames.json', tunenames)
sizes['tunelinks.json'] = dump('tunelinks.json', tunelinks)
cp = outlinks.cpdl()
print('texts with CPDL settings or text page:', len(cp))
sizes['cpdl.json'] = dump('cpdl.json', cp)
sizes['people.json'] = dump('people.json', plist, True)
import nordic_site   # 2026-12-16 (release 1.0): Nordic tune index and Zahn's source list
if os.path.exists(os.path.join(CORE, 'nordic_tunes.csv')):
    nd = nordic_site.nordic(CORE); sizes['nordic.json'] = dump('nordic.json', nd)
    print('nordic tunes', len(nd['t']), 'with texts', sum(1 for x in nd['t'] if x[10]), '| Zahn tunes with Nordic names', len(nd['z']))
if os.path.exists(os.path.join(CORE, 'zahn_sources.csv')):
    zs = nordic_site.sources(CORE); sizes['zsources.json'] = dump('zsources.json', zs, True)
if os.path.exists(os.path.join(CORE, 'nordic_tunes.csv')):
    cv = nordic_site.convert(CORE, tunelinks, {tu[0] for tu in tunes}); sizes['convert.json'] = dump('convert.json', cv)
    print('converter rows', len(cv['rows']), collections.Counter(r[0] for r in cv['rows']).most_common())
    print('zahn sources', len(zs), '| tunes with a source no.', sum(1 for tu in tunes if tu[18]))
dsz = 0
for b, d in details.items():
    dsz += dump(f'details/{b}.json', d)
langs = collections.Counter(t[1] for t in texts.values())
meta = {'built': datetime.date.today().isoformat(), 'release': '1.1',
        'base': (lambda m: f'DATA v{m.group(1)}, Zahn master v{m.group(2)}, Zahn texts and links v{m.group(3)}' if m else '')(
            re.search(r'DATA v(\d+), Zahn master v(\d+) and Zahn texts and links v(\d+)', open(os.path.join(REL, 'README.md'), encoding='utf-8').read())),
        'texts': len(texts), 'langs': langs, 'tunes': sum(1 for tu in tunes if not tu[17]), 'links': len(links),
        'appearances': len(appear), 'hymnals': len(hymnals), 'people': len(plist)}
dump('meta.json', meta)
print(json.dumps(meta, ensure_ascii=False))
print(sizes, 'details', dsz, len(details), 'files')
print('badges parent', collections.Counter(t[6] for t in texts.values() if t[5]))
print('badges links', collections.Counter((l[2], l[3]) for l in links))
print('unnamed hymnals', [h['code'] for h in hymnals if not h['named']])
