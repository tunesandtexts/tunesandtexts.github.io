"""2026-12-16 (release 1.0): site data for the Nordic tune index and Zahn's source list.
nordic(core) -> {'t': [[id, name, other names (cleaned), tradition, earliest source, all sources, origin / composer, compared with Zahn,
                       possible Zahn tune, opening notes read, [[text id, where the link comes from]]]], 'z': {Zahn no: [[name, source, status]]}}
sources(core, tunes) -> [[no, year, short form, title, compiler, place, printer, edition, type, library, notes, page, confidence, scan URL]]
Text <-> Nordic tune links come from scandinavian_texts.csv: 'Nordic tune(s)' (tune names in hymnals), the Bielefeldt 1900 and the
koralbogen.dk columns (melody lists). OCR-damaged other names (long s, digits, stray letters) are left off the site; the CSV keeps them all."""
import csv, os, re, difflib, unicodedata


def _rd(core, name):
    with open(os.path.join(core, name), encoding='utf-8-sig') as f:
        return list(csv.DictReader(f))


def _k(s):
    s = unicodedata.normalize('NFKD', str(s).lower()).encode('ascii', 'ignore').decode()
    return re.sub(r'[^a-z]', '', s.replace('aa', 'a'))


def _clean_names(name, others):
    out, seen = [], {_k(name)}
    for o in [x.strip() for x in others.split(' | ') if x.strip()]:
        if re.search(r'[ſ\d_|\\]|\s[a-zæøå]\s*$|^\W', o) or len(o) < 6:
            continue
        k = _k(o)
        if k in seen or difflib.SequenceMatcher(None, _k(name)[:len(k)], k).ratio() < 0.88:
            continue
        seen.add(k); out.append(o)
    return out[:8]


SRCCOL = {'Nordic tune(s) (index v2, 2026-12-09)': 'tune name in a hymnal',
          'Bielefeldt 1900 melodies (Psalmebog for Kirke og Hjem) (2026-12-10)': 'Bielefeldt 1900 melody list',
          'koralbogen.dk melodies (2026-12-09)': 'koralbogen.dk melody list'}


def nordic(core):
    T = _rd(core, 'nordic_tunes.csv')
    ids = {r['Tune ID'] for r in T}
    texts = {}
    for r in _rd(core, 'scandinavian_texts.csv'):
        for col, how in SRCCOL.items():
            for tid in re.findall(r'\b[A-Z]{2}-T\d{4}\b', r.get(col, '') or ''):
                if tid in ids:
                    texts.setdefault(tid, {}).setdefault(r['Text ID'], how)
    out = []
    for r in T:
        tid = r['Tune ID']
        out.append([tid, r['Name'], _clean_names(r['Name'], r['Other names (as printed)']), r['Tradition'], r['Earliest source in our files'],
                    r['All sources'], r['Origin / composer (as the sources say)'], r['Compared with Zahn'], r['Possible Zahn tune (unconfirmed)'],
                    r['Opening notes read'], sorted([[t, h] for t, h in texts.get(tid, {}).items()])])
    z = {}
    for r in _rd(core, 'nordic_names_for_zahn_tunes.csv'):
        no = (r['Zahn no.'] or '').split()[0] if r['Zahn no.'] else ''
        if no:
            z.setdefault(no, []).append([r['Nordic name (as printed)'], r['Source'], r['Status of the Zahn link']])
    return {'t': out, 'z': z}


def sources(core):
    sc = {}
    if os.path.exists(os.path.join(core, 'zahn_source_scans.csv')):   # 2026-12-16: digitized copies, [url, host, match, what]
        for r in _rd(core, 'zahn_source_scans.csv'):
            sc.setdefault(r['Zahn source no.'], []).append([r['Digitized copy (link)'], r['Host'], r["Match with Zahn's entry"], r['What the scan is']])
    return [[r['Zahn source no.'], r['Year'], r['Derived short form (vol 6 run)'] or r['Short form'], r['Full title'], r['Compiler / editor'], r['Place'],
             r['Printer / publisher'], r['Edition / part'], r['Type'], r['Library / copy location'], r['Notes'], r['Page'], r['Confidence'],
             r['Scan page in Zahn vol. 6 URL'], sc.get(r['Zahn source no.'], [])] for r in _rd(core, 'zahn_sources.csv')]


# ---------------------------------------------------------------- tune number converter (2026-12-16)
# One row per (book, number) -> tune: [system, number, target ('Z' Zahn no. / 'N' Nordic ID), id, label as the source prints it, badge]
SYSTEMS = [  # code, display name, regex on a source string (group 1 = number)
    ('breitendich', 'Breitendich, Choral-Bog 1764 (page)', r'Breitendich(?: 1764|, Fuldstændig Choral-Bog \(1764\)),? p\. (\d+)'),
    ('foltmar', 'Foltmar, Choral-Bog 1785 MS (no.)', r'Foltmar(?: 1785 \(MS\)|, Dansk Choral-Bog \(manuscript, 1785\)),? no\. (\d+)'),
    ('lindeman', 'Lindeman, Koralbog 1873 (no.)', r'Lindeman 1873 no\. (\d+)'),
    ('berggreen', 'Berggreen, Melodier 1853 / Psalmemelodier 10th ed. (no.)', r'Berggreen,[^;]*?(?:Psalmemelodier \(10th ed\.\) no\.|\(1st ed\., 1853\), Nr\.) (\d+)'),
    ('bielefeldt', 'Bielefeldt, Melodier 1900 (no.)', r'Bielefeldt(?: 1900|, Melodier til Psalmebog for Kirke og Hjem \(1900\)),? no\. (\d+[a-z]?)'),
    ('haeffner', 'Haeffner, Svensk Choralbok 1820 (no.)', r'Haeffner, Svensk Choralbok \(1820\), no\. (\d+)'),
    ('kingograd', 'Kingo, Gradual 1699 (page)', r'Kingo, Gradual \(1699\), p\. (\d+)'),
    ('kingo', 'Kingo hymnal, 1833 printing (page, melody lines)', r'Kingo hymnal \(1833 ed\.\) p\. (\d+)'),
    ('koral', 'Koralpsalmboken 1697 (hymn no.)', r'Koralpsalmboken, Then Swenska Psalm-Boken \(1697\), no\. (\d+)'),
    ('pontoppidan', 'Pontoppidan, Psalme-Bog 1740 (hymn no.)', r'Pontoppidan 1740 no\. (\d+)'),
    ('guldberg', 'Guldberg, Psalme-Bog 1779 (page)', r'Guldberg 1779 p\. (\d+)'),
    ('dds', 'Den Danske Salmebog 2002 (hymn no.)', r'Den Danske Salmebog 2002 no\. (\d+)'),
    ('koralbogen', 'koralbogen.dk (no.)', r'koralbogen\.dk no\. (\d+)'),
    ('virsikirja', 'Virsikirja 1986 (hymn no.)', r'Virsikirja 1986 no\. (\d+)'),
]


def _badge(s):
    s = (s or '').lower()
    return 'c' if s.startswith('check') else 'p' if 'probable' in s[:40] else ''


def convert(core, tunelinks, tune_ids):
    out, seen = [], set()
    def add(src, target, tid, label, b):
        for code, _, rx in SYSTEMS:
            for m in re.finditer(rx, src):
                k = (code, m.group(1), target, tid)
                if k not in seen:
                    seen.add(k); out.append([code, m.group(1), target, tid, label, b])
    for no, v in tunelinks.items():
        for p in v.get('pg', []):
            add(p[0], 'Z', no, p[0].split(': ', 1)[-1].split(' — ')[0], 'p' if p[2] == 'probable' else '')
    for r in _rd(core, 'nordic_names_for_zahn_tunes.csv'):
        no = (r['Zahn no.'] or '').split()[0] if r['Zahn no.'] else ''
        if no in tune_ids: add(r['Source'], 'Z', no, r['Nordic name (as printed)'], _badge(r['Status of the Zahn link']))
    for r in _rd(core, 'nordic_tunes.csv'):
        for s in r['All sources'].split(';'):
            add(s.strip(), 'N', r['Tune ID'], r['Name'], '')
    for no, v in tunelinks.items():   # BWV numbers from outlinks (bach_settings.csv is written later in the pipeline)
        for b in v.get('bwv', []):
            if no in tune_ids: out.append(['bwv', b[0], 'Z', no, b[1], ''])
    return {'systems': [[c, n] for c, n, _ in SYSTEMS] + [['bwv', 'Bach, BWV number']], 'rows': out}
