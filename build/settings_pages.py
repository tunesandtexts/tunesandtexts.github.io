"""v2 (2026-12-14, DATA v195): + Kingo's Gradual (1699, melody only; kingo_graduale_1699_melodies.csv), Berggreen's four-voice Melodier (1st ed. 1853), Bielefeldt's Melodier til Psalmebog for Kirke og Hjem
(1900) and Haeffner's Svensk Choralbok (1820), from the column 'Zahn tune for the settings link (2026-12-14)' of berggreen_origins.csv,
bielefeldt_1900_melodies.csv and haeffner_1820_melodies.csv (probable ties; see DATA v195).
v1 (2026-12-14): links from Zahn tunes to the page of a public-domain chorale book that prints a setting of the tune.
Reads data/sources/*.csv of a release (the 'Scan page (link, 2026-12-14)' columns) and data/sources/songbook_links.csv (only books with
'Settings link?' = yes are used: public domain and music printed). Returns {zahn no: [[label, url, note], ...]} for tunelinks.json key 'pg'.
Breitendich 1764 (melody + figured bass; Google Books) and Foltmar 1785 (manuscript chorale book; archive.org) from their identification
columns. Pontoppidan 1740, Guldberg 1779, Kingo and Belsheim 1876 print words only and are never used."""
import csv, os, re

def _rd(rel, name):
    p = os.path.join(rel, 'data', 'sources', name)
    if not os.path.exists(p): return []
    with open(p, encoding='utf-8-sig') as f: return list(csv.DictReader(f))

def _zno(s):
    m = re.match(r'\s*▶?\s*(\d+[a-z]?)\b', s or '')
    return m.group(1) if m else ''

LINK, URL = 'Scan page (link, 2026-12-14)', 'Scan page (link, 2026-12-14) URL'
TIE = 'Zahn tune for the settings link (2026-12-14)'

def _ties(s):
    """'7377d (probable: …); 4457 (…)' -> [(zahn no, note)]"""
    return [(m.group(1), 'probable' if 'probable' in m.group(2) else '') for m in re.finditer(r'(\d+[a-z]?) \(([^)]*)\)', s or '')]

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
    if 'Berggreen' in ok:
        for r in _rd(rel, 'berggreen_origins.csv'):
            head = re.sub(r'\s+—.*$', '', r.get('Berggreen 1853 heading (2026-12-14)', ''))
            for no, note in _ties(r.get(TIE)):
                add(no, f"Berggreen, Melodier … udsatte for fire Syngestemmer (1st ed., 1853), {head} — four voices", r[URL], note)
    if 'Bielefeldt 1900' in ok:
        for r in _rd(rel, 'bielefeldt_1900_melodies.csv'):
            for no, note in _ties(r.get(TIE)):
                add(no, f"Bielefeldt, Melodier til Psalmebog for Kirke og Hjem (1900), no. {r['Melody no.']}: {r['Name (as printed)']} — four voices", r[URL], note)
    if 'Haeffner 1820' in ok:
        for r in _rd(rel, 'haeffner_1820_melodies.csv'):
            for no, note in _ties(r.get(TIE)):
                add(no, f"Haeffner, Svensk Choralbok (1820), no. {r['Melody no.']} — four voices with figures", r[URL], note)
    if 'Kingo Graduale 1699' in ok:
        for r in _rd(rel, 'kingo_graduale_1699_melodies.csv'):
            for no, note in _ties(r.get(TIE)):
                add(no, f"Kingo, Gradual (1699), p. {r['Printed page']}: {r['Hymn (heading over the notes, as printed)']} — melody", r[URL], note)
    return out
