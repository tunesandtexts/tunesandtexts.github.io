"""v5 (2026-12-23): + Thomissøn 1569. v4 (2026-12-23): + Landstad 1893. v3 (2026-12-22): + König 1738. v2 (2026-12-22): the dictionary section names every book now used.
2026-12-14: data/core/settings_pages.csv from site-data/tunelinks.json ('pg', built by settings_pages.py) and its
section in DATA_DICTIONARY.md. Run after build_site_data and rel_extras_v3. Usage: python3 rel_settings_pages_v1.py <release dir> <site-data dir>"""
import csv, json, re, sys
R, SD = sys.argv[1:3]
TL = json.load(open(f'{SD}/tunelinks.json', encoding='utf-8'))
n = 0
with open(f'{R}/data/core/settings_pages.csv', 'w', newline='', encoding='utf-8') as f:
    w = csv.writer(f); w.writerow(['Zahn no.', 'Book and page', 'Note', 'URL'])
    for no in sorted(TL, key=lambda z: (int(re.sub(r'\D', '', z) or 0), z)):
        for lab, url, note in TL[no].get('pg', []): w.writerow([no, lab, note, url]); n += 1
SEC = ('## settings_pages.csv (core, added 2026-12-14)\nOne row per page of a public-domain chorale book that prints a Zahn tune. **Zahn no.**; '
       '**Book and page** the book, its page or number and the heading as printed; **Note** *probable* where the tune is only probably the same; **URL** the page of the scan. '
       'Only books marked *Settings link? = yes* in data/sources/songbook_links.csv (public domain and music printed) are used; currently Thomissøn 1569, Breitendich 1764, Foltmar 1785 (manuscript), Kingo\'s Gradual 1699, the Swedish Koralpsalmboken 1697, König 1738, Haeffner 1820, Tucher 1848, Layriz 1849–55, Berggreen 1853, the Eisenach melody book 1854, Lindeman 1875, Landstad 1893 and Bielefeldt 1900. The tune is taken from the identification in each book\'s own table in data/sources/; melodies not identified, and ties marked *check*, are left out. '
       'The form of the melody in these books may differ from Zahn\'s. Built by build/settings_pages.py.\n')
f = f'{R}/DATA_DICTIONARY.md'; s = open(f, encoding='utf-8').read()
s = re.sub(r'\n+## settings_pages\.csv \(core.*?(?=\n## |\Z)', '\n', s, flags=re.S)
open(f, 'w', encoding='utf-8').write(s.rstrip('\n') + '\n\n' + SEC)
print('settings_pages rows', n)
