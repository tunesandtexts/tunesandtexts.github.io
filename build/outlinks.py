"""Outside links for the site (added 2026-12-01): people and hymns matched to Wikidata, with Wikipedia, IMSLP,
CPDL, Hymnary, Deutsche Biographie and Bach Digital links taken from the Wikidata items; Bach chorale settings
(BWV) per Zahn tune from bach-chorales.com. Inputs live in links/ (see links/README.md)."""
import csv, json, os, re, urllib.parse
H = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'links')
def tsv(f): return list(csv.DictReader(open(os.path.join(H, f), encoding='utf-8'), delimiter='\t'))
WIKI = [('enwiki', 'Wikipedia (English)'), ('dewiki', 'Wikipedia (German)'), ('dawiki', 'Wikipedia (Danish)'),
        ('nowiki', 'Wikipedia (Norwegian)'), ('svwiki', 'Wikipedia (Swedish)')]
def u(x): return x if x.startswith('http') else ''

def people(plist):
    by = {r['gnd']: r for r in tsv('people_wikidata_2026-12-01.tsv')}
    n = 0
    for p in plist:
        r = by.get(p.get('gnd', ''))
        x = []
        if r:
            x.append(['Wikidata', 'https://www.wikidata.org/wiki/' + r['qid']])
            x += [[lab, 'https://' + k[:2] + '.wikipedia.org/wiki/' + urllib.parse.quote(r[k].replace(' ', '_'), safe=':_(),')] for k, lab in WIKI if r.get(k)]
            if r.get('imslp'): x.append(['IMSLP', 'https://imslp.org/wiki/' + urllib.parse.quote(r['imslp'].replace(' ', '_'), safe=':_(),')])
            if r.get('cpdl'): x.append(['CPDL', 'https://www.cpdl.org/wiki/index.php/' + urllib.parse.quote(r['cpdl'].replace(' ', '_'), safe=':_(),')])
            if r.get('hymnary_author'): x.append(['hymnary.org', 'https://hymnary.org/person/' + r['hymnary_author']])
            if r.get('deutsche_biographie'): x.append(['Deutsche Biographie', 'https://www.deutsche-biographie.de/pnd' + r['deutsche_biographie'] + '.html'])
            if r.get('bach_digital_person'): x.append(['Bach digital', 'https://www.bach-digital.de/receive/BachDigitalPerson_agent_' + r['bach_digital_person']])
            n += 1
        if p.get('gnd'): x.append(['GND', 'https://d-nb.info/gnd/' + p['gnd']])
        if p.get('viaf'): x.append(['VIAF', 'https://viaf.org/viaf/' + p['viaf']])
        if x: p['x'] = x
    return n

def texts(texts):
    n = 0
    for r in tsv('text_links_2026-12-01.tsv'):
        t = texts.get(r['text_id'])
        if not t: continue
        x = [['Wikidata', 'https://www.wikidata.org/wiki/' + r['qid']]]
        x += [[lab, r[k[:2] + 'w']] for k, lab in WIKI if r.get(k[:2] + 'w')]
        if r['cp']: x.append(['CPDL', u(r['cp']) or 'https://www.cpdl.org/wiki/index.php/' + urllib.parse.quote(r['cp'].replace(' ', '_'), safe=':_(),')])
        if r['im']: x.append(['IMSLP', u(r['im']) or 'https://imslp.org/wiki/' + urllib.parse.quote(r['im'].replace(' ', '_'), safe=':_(),')])
        fl = t[7]
        d = next((f for f in fl if isinstance(f, dict) and 'links' in f), None)
        if d is None: d = {'links': []}; fl.append(d)
        d['links'] += x
        n += 1
    return n

def norm(s): return re.sub(r'[^a-z]', '', s.lower().replace('ä', 'a').replace('ö', 'o').replace('ü', 'u').replace('ß', 'ss'))

def tunes(tunenames, tune_ids):
    out = {}
    for bwv, given, no, head in json.load(open(os.path.join(H, 'bwv_zahn.json'))):
        if no in tune_ids:
            out.setdefault(no, {}).setdefault('bwv', []).append([bwv, head])
    if '1915' in tune_ids:   # bach-chorales.com: "O Traurigkeit, o Herzeleid!", BWV deest, Zahn 1915
        out.setdefault('1915', {}).setdefault('bwv', []).append(['deest', 'O Traurigkeit, o Herzeleid!'])
    name2no = {}
    for no, names in tunenames.items():
        for nm, c in names:
            if not c: name2no.setdefault(norm(nm), set()).add(no)
    for r in tsv('wd_htune.tsv'):
        k = norm(r['htu'].replace('_', ''))
        hits = set()
        for nm, nos in name2no.items():
            if len(nm) >= 10 and (k == nm or k.startswith(nm)):
                hits |= nos
        if len(hits) != 1: continue
        no = hits.pop()
        x = [['Wikidata', 'https://www.wikidata.org/wiki/' + r['item']]]
        x += [[lab, r[k2[:2] + 'w']] for k2, lab in WIKI if r.get(k2[:2] + 'w')]
        if r['cp']: x.append(['CPDL', 'https://www.cpdl.org/wiki/index.php/' + urllib.parse.quote(r['cp'].replace(' ', '_'), safe=':_(),')])
        if r['im']: x.append(['IMSLP', 'https://imslp.org/wiki/' + urllib.parse.quote(r['im'].replace(' ', '_'), safe=':_(),')])
        out.setdefault(no, {})['x'] = x
    return out

NOT_TEXT_PAGES = {'Benedictus', 'Gelobt sei Gott', 'Hymns Ancient and Modern, New Standard'}  # not in CPDL's Category:Text pages (checked 2026-12-01)
def cpdl():
    """CPDL works and text pages matched to our first lines (links/cpdl_hits.json, from links/cpdl_match.py).
    Returns {text_id: [text page title or '', [[work title, composer, catalogue no.], ...]]}."""
    h = json.load(open(os.path.join(H, 'cpdl_hits.json'), encoding='utf-8'))
    out = {}
    for tid, v in h.items():
        tp = v['text'] if v['text'] not in NOT_TEXT_PAGES else ''
        w = sorted(v['works'], key=lambda x: (x[1] == 'Anonymous', x[1], x[0]))
        if tp or w: out[tid] = [tp, w]
    return out
