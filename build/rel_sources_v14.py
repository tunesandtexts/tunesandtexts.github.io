# 2026-12-28 (v14): the public domain MIDI files of the Cyber Hymnal are on the site (DATA v285)
# 2026-12-28 (v13): + the Cyber Hymnal (DATA v282)
# 2026-12-23 (v11): + Gellert and Münter (DATA v232)
# 2026-12-23 (v10): + Thomissøn 1569, melodies (DATA v231)
# 2026-12-23 (v9): + Landstad 1893 (DATA v230)
"""v3 (2026-12-22): + the four chorale books at the Bavarian State Library linked in DATA v219–v221.
v2 (2026-12-14): + the archive.org scans linked melody by melody in DATA v195.
2026-12-14: SOURCES.md and SOURCE_AUDIT.csv — the scans linked page by page in DATA v194 and the book list
data/sources/songbook_links.csv. Idempotent. Usage: python3 rel_sources_v1.py <release dir>"""
import csv, sys
R = sys.argv[1]
ADD = [
 ('Scans linked page by page (DATA v194)', 'archive.org (uploads of public-domain scans from the Royal Danish Library (kb.dk), HathiTrust, GUPEA and IMSLP), nb.no (Belsheim 1876), Google Books (Breitendich 1764)',
  'sources/pontoppidan_1740_check, breitendich_1764_melodies, guldberg_1779_melody_lines, belsheim_1876, foltmar_1785_melodies, kingo_hymnal_melody_lines (column Scan page); tune pages',
  'page links only (no images)', 'public domain (books printed 1740–1876)', 'publication date', 'none', 'link to the page; no images copied',
  'Page scans: Royal Danish Library, National Library of Norway, Google Books, via archive.org where re-hosted'),
 ('Songbook list (songbook_links.csv)', 'compiled by this project from the hymnals and chorale books our tables cite',
  'sources/songbook_links', 'title, year, public-domain status, scan host and ID, page-link rule', "project's own work", 'n/a', 'none',
  'keep; books in copyright (published 1931 or later) are linked only as hymnal appearances, never as a source of settings', 'Tunes and Texts (this project)'),
 ('Den Danske Salmebog (1953)', "owner's scan (OCR by Claude)", 'core/scandinavian_texts (column Den Danske Salmebog 1953)',
  'hymn numbers, credit lines, melody headings', 'in copyright', 'publication date', 'low', 'numbers and credits cited; no texts', 'Den Danske Salmebog (1953)'),
 ('Chorale books linked melody by melody (DATA v195)', "archive.org (owner's uploads: Berggreen 1853 and Bielefeldt 1900 from the Royal Danish Library, Haeffner 1820 from IMSLP, Kingo's Gradual 1699 from Early European Books / Royal Danish Library)",
  'sources/berggreen_origins (Scan page), bielefeldt_1900_melodies, haeffner_1820_melodies, kingo_graduale_1699_melodies; tune pages',
  'page links, melody numbers and headings (no images)', 'public domain (books printed 1699–1900)', 'publication date', 'none', 'link to the page; no images copied',
  'Page scans: Royal Danish Library, IMSLP, Early European Books (ProQuest), via archive.org'),
 ('Gellert 1757, Münter 1772–74 and St. Petri 1760 (DATA v232–v234)', 'Gellert, Geistliche Oden und Lieder (Project Gutenberg 22167); Balthasar Münter, Geistliche Lieder I (2nd ed., Leipzig 1773) and II (Leipzig 1774), Bavarian State Library, Munich (MDZ, bsb11261185 and bsb11261186); Neues Gesangbuch für die deutsche St. Petri Gemeine (Copenhagen: Rothe, 1760; MDZ, bsb11288547); J. N. Skaar, Norsk Salmehistorie (1879–80; Project Runeberg); counts of the translated hymns from J. Belsheim, Oversigt over Kirkens Salmesang (2nd ed., 1889), Royal Danish Library',
  'core/de_texts_added, core/scandinavian_texts (Link status)', 'first lines, titles and numbers (no full texts, no images)', 'public domain (printed 1757–1889)', 'publication date', 'none', 'cited; no texts or images copied', 'Bayerische Staatsbibliothek (MDZ); Project Gutenberg; Royal Danish Library'),
 ('Thomissøn 1569, melodies (DATA v231)', 'Hans Thomissøn, Den danske Psalmebog (Copenhagen: Lorentz Benedicht, 1569): scan of the original at the National Library of Norway (nb.no)',
  'sources/thomisson_1569_hymns; core/settings_pages; tune pages', 'openings of the one-voice melodies in scale steps, page links (no images)', 'public domain (printed 1569)', 'publication date', 'none', 'link to the page; no images copied', 'Page scans: National Library of Norway (Nasjonalbiblioteket)'),
 ('Landstad 1893, melodies (DATA v230)', 'M. B. Landstads Kirkesalmebog, with three-part settings by Chr. Cappelen and Olaf Paulus (Kristiania: Huseby & Co., [1893]): scan of the Royal Danish Library copy on archive.org',
  'sources/landstad_1893_melodies; core/settings_pages; tune pages', 'numbers, source lines, openings in note names, page links (no images)', 'public domain (printed 1893)', 'publication date', 'none', 'link to the page; no images copied', 'Page scans: Royal Danish Library, via archive.org'),
 ('Chorale books linked melody by melody (DATA v219–v221)', "Bavarian State Library, Munich (MDZ, digitale-sammlungen.de): Tucher 1848, Layriz 1849–55, the Eisenach melody book 1854, Lindeman 1875",
  'sources/tucher_1848_melodies, layriz_1849_55_melodies, eisenach_1854_melodies, lindeman_1875_melodies; tune pages',
  'page links, melody numbers, headings and source notes (no images)', 'public domain (books printed 1848–1875)', 'publication date', 'none', 'link to the page; no images copied',
  'Page scans: Bayerische Staatsbibliothek (MDZ)'),
 ('König 1738, linked tune by tune (DATA v224)', "Bavarian State Library, Munich (MDZ, digitale-sammlungen.de): J. B. König, Harmonischer Lieder-Schatz (Frankfurt 1738)",
  'sources/koenig_1738_melodies; tune pages', 'page links (no images)', 'public domain (printed 1738)', 'publication date', 'none', 'link to the page; no images copied',
  'Page scans: Bayerische Staatsbibliothek (MDZ)'),
]
with open(f'{R}/SOURCE_AUDIT.csv', encoding='utf-8') as f: rows = list(csv.reader(f))
have = {r[0] for r in rows}
with open(f'{R}/SOURCE_AUDIT.csv', 'w', newline='', encoding='utf-8') as f:
    w = csv.writer(f); w.writerows(rows + [list(a) for a in ADD if a[0] not in have])
s = open(f'{R}/SOURCES.md', encoding='utf-8').read()
if '**Chorale books linked melody by melody (DATA v195)**' not in s and '**Scans linked page by page (DATA v194)**' in s:
    a = next(x for x in ADD if x[0].endswith('(DATA v195)'))
    s = s.replace('- **Scans linked page by page (DATA v194)**', f'- **{a[0]}** ({a[1]}). Took: {a[3]}. Terms: {a[4]}. Credit: {a[8]}.\n- **Scans linked page by page (DATA v194)**', 1)
    open(f'{R}/SOURCES.md', 'w', encoding='utf-8').write(s)
if '**Scans linked page by page (DATA v194)**' not in s:
    lines = ''.join(f'- **{a[0]}** ({a[1]}). Took: {a[3]}. Terms: {a[4]}. Credit: {a[8]}.\n' for a in ADD)
    lines += '- Hymnals and chorale books cited since DATA v99 are listed with title, year and public-domain status in `data/sources/songbook_links.csv`; the reference works (Fischer, Fischer–Tümpel, Wackernagel, Koch, König, Malling, Skaar, Högmarck, Beckman, Hallio) are named in the column headings and in DATA_DICTIONARY.md. Only numbers, first lines, credits and short notes are taken from them.\n'
    s = s.replace('\n## Required notices', '\n' + lines + '\n## Required notices', 1)
    open(f'{R}/SOURCES.md', 'w', encoding='utf-8').write(s)
s = open(f'{R}/SOURCES.md', encoding='utf-8').read()
if '**Chorale books linked melody by melody (DATA v219–v221)**' not in s:
    a = ADD[-1]; k = '- **Chorale books linked melody by melody (DATA v195)**'; assert k in s
    s = s.replace(k, f'- **{a[0]}** ({a[1]}). Took: {a[3]}. Terms: {a[4]}. Credit: {a[8]}.\n' + k, 1)
    open(f'{R}/SOURCES.md', 'w', encoding='utf-8').write(s)
print('sources ok')
# 2026-12-22 (v8): + Thomissøn 1569 in full (DATA v229); (v7): + Landstad 1869 in full (DATA v228); (v6): + Kingo 1699 in full and the 1740 register (DATA v227); (v5): + Guldberg 1778 in full (DATA v226)
G5 = ("Hymnals of Thomissøn, Guldberg, Kingo and Landstad listed in full (DATA v226–v229)", 'Thomissøn, Den danske Psalmebog 1569: numbers, leaves and headings from the edition of Det Danske Sprog- og Litteraturselskab (salmer.dsl.dk), page links to the scan at the National Library of Norway (nb.no); Guldberg, Psalme-Bog 1778, 1779 printing; Kingo, Gradual 1699, and his hymnal in the 1833 reprint; the register of Pontoppidan 1740; Landstad, Kirkesalmebog 1869, in the edition of 1893 (first lines and writers from the hymnary.org index): scans of the Royal Danish Library on archive.org; Birgitte Boye\'s share from Kalliope (kalliope.org)',
      'sources/thomisson_1569_hymns, guldberg_1778_hymns, kingo_1699_hymns, landstad_1869_hymns; core/scandinavian_texts, scandinavian_appearances, scandinavian_tune_links', 'first lines, numbers, pages and melody headings (no full texts, no images)', 'public domain (printed 1569–1893)', 'publication date', 'none',
      'link to the page; no images copied', 'Page scans: Royal Danish Library, via archive.org')
rows = list(csv.reader(open(f'{R}/SOURCE_AUDIT.csv', encoding='utf-8')))
if G5[0] not in {r[0] for r in rows}:
    with open(f'{R}/SOURCE_AUDIT.csv', 'w', newline='', encoding='utf-8') as f: csv.writer(f).writerows(rows + [list(G5)])
s = open(f'{R}/SOURCES.md', encoding='utf-8').read(); k = '- **Scans linked page by page (DATA v194)**'; assert k in s
if G5[0] not in s: open(f'{R}/SOURCES.md', 'w', encoding='utf-8').write(s.replace(k, f'- **{G5[0]}** ({G5[1]}). Took: {G5[3]}. Terms: {G5[4]}. Credit: {G5[8]}.\n' + k, 1))
s = open(f'{R}/SOURCES.md', encoding='utf-8').read(); G6 = next(a for a in ADD if a[0].startswith('Landstad 1893'))
if G6[0] not in s: open(f'{R}/SOURCES.md', 'w', encoding='utf-8').write(s.replace(k, f'- **{G6[0]}** ({G6[1]}). Took: {G6[3]}. Terms: {G6[4]}. Credit: {G6[8]}.\n' + k, 1))
s = open(f'{R}/SOURCES.md', encoding='utf-8').read(); G7 = next(a for a in ADD if a[0].startswith('Thomissøn 1569, melodies'))
if G7[0] not in s: open(f'{R}/SOURCES.md', 'w', encoding='utf-8').write(s.replace(k, f'- **{G7[0]}** ({G7[1]}). Took: {G7[3]}. Terms: {G7[4]}. Credit: {G7[8]}.\n' + k, 1))
s = open(f'{R}/SOURCES.md', encoding='utf-8').read(); G8 = next(a for a in ADD if a[0].startswith('Gellert 1757'))
if G8[0] not in s: open(f'{R}/SOURCES.md', 'w', encoding='utf-8').write(s.replace(k, f'- **{G8[0]}** ({G8[1]}). Took: {G8[3]}. Terms: {G8[4]}. Credit: {G8[8]}.\n' + k, 1))

s = open(f'{R}/SOURCES.md', encoding='utf-8').read()
G9 = ('The Cyber Hymnal (DATA v282, v285)', 'http://www.hymntime.com/tch/, ed. Richard W. Adams: the MIDI archives offered on its download page', 'sources/cyber_hymnal_tunes; tune pages; midi/ (website only)', 'tune names, credits, and the MIDI files marked as public domain (no texts)', 'the copied files are marked "Public Domain", most of them "Courtesy of the Cyber Hymnal"', 'notes in the files', 'low', 'files without the mark are not copied', 'MIDI files: courtesy of the Cyber Hymnal (hymntime.com)')
s = ''.join(l for l in s.splitlines(True) if not l.startswith('- **The Cyber Hymnal (DATA v282)**'))
rows = [r for r in csv.reader(open(f'{R}/SOURCE_AUDIT.csv', encoding='utf-8')) if r[0] != 'The Cyber Hymnal (DATA v282)']
if G9[0] not in {r[0] for r in rows}:
    with open(f'{R}/SOURCE_AUDIT.csv', 'w', newline='', encoding='utf-8') as f: csv.writer(f).writerows(rows + [list(G9)])
if G9[0] not in s: open(f'{R}/SOURCES.md', 'w', encoding='utf-8').write(s.replace(k, f'- **{G9[0]}** ({G9[1]}). Took: {G9[3]}. Terms: {G9[4]}. Credit: {G9[8]}.\n' + k, 1))
