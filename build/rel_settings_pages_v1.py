"""2026-12-14: data/core/settings_pages.csv from site-data/tunelinks.json ('pg', built by settings_pages.py) and its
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
       'Only books marked *Settings link? = yes* in data/sources/songbook_links.csv (public domain and music printed) are used; so far Breitendich, Fuldstændig Choral-Bog (1764, melody and figured bass; Google Books) '
       'and Foltmar, Dansk Choral-Bog (manuscript, 1785; archive.org). The tune is taken from the identification in breitendich_1764_melodies.csv and foltmar_1785_melodies.csv; rows "not identified" are left out. '
       'The form of the melody in these books may differ from Zahn\'s. Built by build/settings_pages.py.\n')
f = f'{R}/DATA_DICTIONARY.md'; s = open(f, encoding='utf-8').read()
if '## settings_pages.csv (core' not in s: open(f, 'w', encoding='utf-8').write(s.rstrip('\n') + '\n\n' + SEC)
print('settings_pages rows', n)
