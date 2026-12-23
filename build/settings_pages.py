"""v9 (2026-12-23, DATA v231): + Thomissøn 1569 (one-voice melodies; thomisson_1569_hymns.csv).
v8 (2026-12-23, DATA v230): + Landstad 1893 (three voices, Cappelen and Paulus; landstad_1893_melodies.csv).
v7 (2026-12-22, DATA v224): + König 1738 (melody and figured bass; koenig_1738_melodies.csv).
v6 (2026-12-22, DATA v221): + Eisenach melody book 1854 and Tucher 1848 (four voices; eisenach_1854_melodies.csv, tucher_1848_melodies.csv).
v5 (2026-12-21, DATA v220): + Layriz, Kern des deutschen Kirchengesangs, vols I-III (four voices; layriz_1849_55_melodies.csv); ties marked (check: ...) are skipped in every book.
v4 (2026-12-21, DATA v219): + Lindeman 1875 (Melodier til Landstads Salmebog, Hefte 1-2, four voices; lindeman_1875_melodies.csv).
v3 (2026-12-16, DATA v214): + Koralpsalmboken 1697 (melody with each hymn; koralpsalmboken_1697_melodies.csv, column 'Zahn tune for the settings link (2026-12-16)').
v2 (2026-12-14, DATA v195): + Kingo's Gradual (1699, melody only; kingo_graduale_1699_melodies.csv), Berggreen's four-voice Melodier (1st ed. 1853), Bielefeldt's Melodier til Psalmebog for Kirke og Hjem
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
    return [(m.group(1), 'probable' if 'probable' in m.group(2) else '') for m in re.finditer(r'(\d+[a-z]?) \(([^)]*)\)', s or '') if not m.group(2).startswith('check')]

def pages(rel, tune_ids):
    ok = {r['Book (as in our data)'] for r in _rd(rel, 'songbook_links.csv') if r.get('Settings link?') == 'yes'}
    out = {}
    def add(no, lab, url, note):
        if no in tune_ids and url:
            L = out.setdefault(no, [])
            if not any(x[1] == url for x in L): L.append([lab, url, note])
    if 'Thomissøn 1569' in ok:
        for r in _rd(rel, 'thomisson_1569_hymns.csv'):
            for no, note in _ties(r.get('Zahn tune for the settings link (2026-12-23)')):
                add(no, f"Thomissøn, Den danske Psalmebog (1569), leaf {r['Leaf']}: {r['First line (as printed 1569)']} — melody", r['Scan page of the melody (link, 2026-12-23) URL'], note)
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
    if 'Koralpsalmbok 1697' in ok:
        for r in _rd(rel, 'koralpsalmboken_1697_melodies.csv'):
            for no, note in _ties(r.get('Zahn tune for the settings link (2026-12-16)')):
                add(no, f"Koralpsalmboken, Then Swenska Psalm-Boken (1697), no. {r['Hymn no. (Swedish hymnal 1695)']}: {r['First line']} — melody", r['Scan page (link, 2026-12-16) URL'], note)
    if 'Lindeman 1875' in ok:
        for r in _rd(rel, 'lindeman_1875_melodies.csv'):
            for no, note in _ties(r.get('Zahn tune for the settings link (2026-12-21)')):
                add(no, f"Lindeman, Melodier til Landstads Salmebog (1875), no. {r['Melody no.']}: {r['First line']} — four voices", r['Scan page (link, 2026-12-21) URL'], note)
    if 'Layriz 1849–55' in ok:
        for r in _rd(rel, 'layriz_1849_55_melodies.csv'):
            for no, note in _ties(r.get('Zahn tune for the settings link (2026-12-21)')):
                add(no, f"Layriz, Kern des deutschen Kirchengesangs {r['Volume']} (1849–55), no. {r['Melody no.']}: {r['First line (modern spelling)']} — four voices", r['Scan page (link, 2026-12-21) URL'], note)
    if 'Eisenach 1854' in ok:
        for r in _rd(rel, 'eisenach_1854_melodies.csv'):
            for no, note in _ties(r.get('Zahn tune for the settings link (2026-12-22)')):
                add(no, f"Eisenach melody book, Die Melodieen des Deutschen Evangelischen Kirchen-Gesangbuchs (1854), no. {r['Melody no.']}: {r['First line (as printed)']} — four voices", r['Scan page (link, 2026-12-22) URL'], note)
    if 'Tucher 1848' in ok:
        for r in _rd(rel, 'tucher_1848_melodies.csv'):
            for no, note in _ties(r.get('Zahn tune for the settings link (2026-12-22)')):
                add(no, f"Tucher, Schatz des evangelischen Kirchengesangs II (1848), no. {r['Melody no.'].rstrip('b')}: {r['First line (as printed)']} — four voices", r['Scan page (link, 2026-12-22) URL'], note)
    if 'König 1738' in ok:
        for r in _rd(rel, 'koenig_1738_melodies.csv'):
            for no, note in _ties(r.get('Zahn tune for the settings link (2026-12-22)')):
                add(no, f"König, Harmonischer Lieder-Schatz (1738), p. {r['Printed page']} — melody and figured bass", r['Scan page (link, 2026-12-22) URL'], note)
    if 'Landstad 1893' in ok:
        for r in _rd(rel, 'landstad_1893_melodies.csv'):
            for no, note in _ties(r.get('Zahn tune for the settings link (2026-12-23)')):
                add(no, f"Landstad, Kirkesalmebog, with settings by Cappelen and Paulus (1893), no. {r['Melody no.']}: {r['First line']} — three voices", r['Scan page (link, 2026-12-23) URL'], note)
    return out
