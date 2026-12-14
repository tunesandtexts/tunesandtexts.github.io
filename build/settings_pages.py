"""2026-12-14: links from Zahn tunes to the page of a public-domain chorale book that prints a setting of the tune.
Reads data/sources/*.csv of a release (the 'Scan page (link, 2026-12-14)' columns of DATA v194) and
data/sources/songbook_links.csv (only books with 'Settings link?' = yes are used: public domain and music printed).
Returns {zahn no: [[label, url, note], ...]} for tunelinks.json key 'pg'.
Books with page links so far: Breitendich 1764 (melody + figured bass; Google Books) and Foltmar 1785 (manuscript
chorale book; archive.org). Pontoppidan 1740, Guldberg 1779, Kingo and Belsheim 1876 print words only."""
import csv, os, re

def _rd(rel, name):
    p = os.path.join(rel, 'data', 'sources', name)
    if not os.path.exists(p): return []
    with open(p, encoding='utf-8-sig') as f: return list(csv.DictReader(f))

def _zno(s):
    m = re.match(r'\s*▶?\s*(\d+[a-z]?)\b', s or '')
    return m.group(1) if m else ''

LINK, URL = 'Scan page (link, 2026-12-14)', 'Scan page (link, 2026-12-14) URL'

def pages(rel, tune_ids):
    ok = {r['Book (as in our data)'] for r in _rd(rel, 'songbook_links.csv') if r.get('Settings link?') == 'yes'}
    out = {}
    def add(no, lab, url, note):
        if no in tune_ids and url:
            L = out.setdefault(no, [])
            if not any(x[1] == url for x in L): L.append([lab, url, note])
    if 'Breitendich 1764' in ok:
        for r in _rd(rel, 'breitendich_1764_melodies.csv'):
            st = r['Status']
            if st.startswith('not identified') or 'REJECTED' in st: continue
            no = _zno(r['Form confirmed in Lindeman 1873 (Norway)']) or _zno(r['View tune: German melody (Claude)'])
            note = 'probable' if 'probable' in st.lower() else ''
            add(no, f"Breitendich, Fuldstændig Choral-Bog (1764), p. {r['Breitendich printed page']}: {r['Melody heading (as printed)']} — melody and figured bass", r[URL], note)
    if 'Foltmar 1785' in ok:
        for r in _rd(rel, 'foltmar_1785_melodies.csv'):
            st = r['Status']
            if st.startswith('not identified') or 'REJECTED' in st: continue
            note = 'probable' if 'probable' in st.lower() else ''
            add(_zno(r['Zahn no.']), f"Foltmar, Dansk Choral-Bog (manuscript, 1785), no. {r['No.']}: {r['Heading (as written)']}", r[URL], note)
    return out
