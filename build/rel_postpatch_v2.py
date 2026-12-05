"""v2 (2026-12-01): also the outside-links / CPDL / Bach sections of the data dictionary and the README update line.
Release 0.9 doc fixes after docs_v5 + docs_patch (2026-11-23). Usage: python3 rel_postpatch_v1.py <release dir> <Zahn texts version, e.g. 12> <date>
 - 'fixed in DATA v9x' -> v90 (docs_v5 rewrites the QC-of-v89 sentence with the current DATA version)
 - Zahn texts and links version and the review date in the README
 - data dictionary: the renamed Text-Tune columns, persons.csv, text_guidance.csv, 'First line before spell check'
 - README: one line on the files new in this build"""
import re, sys
R, ZV, DATE = sys.argv[1:4]
f = f'{R}/README.md'; s = open(f, encoding='utf-8').read()
s = re.sub(r'fixed in DATA v9\d', 'fixed in DATA v90', s)
s = re.sub(r'Zahn texts and links v\d+', f'Zahn texts and links v{ZV}', s)
s = re.sub(r'under review \(2026-11-\d\d\)', f'under review ({DATE})', s)
if 'persons.csv' not in s:
    s = s.replace('## ', f'**New in this build ({DATE}):** `data/core/persons.csv` (authority list of 377 authors, translators and composers with dates and GND/VIAF IDs) and `data/core/text_guidance.csv` (place in the family tree, own/borrowed tunes, copyright guidance per text); German and Danish first lines spell/OCR-checked.\n\n## ', 1)
s = re.sub(r'release 0\.9 \(provisional, 2026-11-\d\d\)', f'release 0.9 (provisional, {DATE})', s)
open(f, 'w', encoding='utf-8').write(s)
import os
for c in (f'{R}/CITATION.cff',):
    if os.path.exists(c):
        t = open(c, encoding='utf-8').read(); open(c, 'w', encoding='utf-8').write(re.sub(r'date-released: \S+', f'date-released: {DATE}', t))
f = f'{R}/DATA_DICTIONARY.md'; s = open(f, encoding='utf-8').read()
s = s.replace('| Tune in Zahn vol. | 11,789 | II | — |', '| Tune in Zahn vol. | 11,789 | II | Volume of Zahn that holds the tune (I–V; "V (Ergänzungen)" = the supplements). Not the volume of the register. |')
s = s.replace('| Register page (Zahn vol. V) | 11,789 | 501 | — |', '| Register page (Zahn vol. V) | 11,789 | 501 | Page of Zahn\'s first-line register, which is printed in Band V, pp. 501–556. |')
if 'persons.csv (core' not in s:
    s += '''

## persons.csv (core, added 2026-11-23)
Authority list: one row per identified author, translator or composer. **Person key** stable ID; **Preferred name** "Surname, Given"; **Name (display)**; **Born / Died** years (German National Library GND where it has the person, otherwise hymnological reference works); **Role**; **GND / GND URL / VIAF** authority-file IDs; **Texts (n) / Tunes (n)** and **Text IDs / Zahn nos.** the texts and tunes credited to the person; **Printed forms** the credits as printed in the sources that were merged into this person. 377 persons, about 83 % of author/composer credits; the rest stay as printed.

## text_guidance.csv (core, added 2026-11-23)
One row per text. **Place in family tree**: original (no original linked above it) or translation; **Original (top of tree)** the text at the top. **Original's own tune(s)**: Zahn tunes of the original that Zahn prints under the original itself (they first appeared with it). **Original's borrowed tune(s)**: tunes the original was sung to that Zahn prints under another text (an original with only "also sung to" tunes counts as borrowed). **Other melodies**: tunes linked to this text that the original does not have. **Copyright status (guidance)**: public domain (printed in a book before 1931, hymnary.org "Public Domain", or every credited person died by 1930) / likely public domain, life + 70 (every credited person died 1931–1955, no printing before 1931 found) / probably in copyright (hymnary.org © notice, or a credited person died 1956 or later or is living) / not known; **Copyright basis** the reason. Guidance from dates, not legal advice.

**First line before spell check (2026-11-23)** (scandinavian_texts, de_texts_added, zahn_texts): the first line before the 2026-11-23 spell/OCR check of German and Danish first lines; empty where nothing changed.
'''
open(f, 'w', encoding='utf-8').write(s)
SEC = '## outside_links.csv (core, added 2026-12-01)\nOne row per outside link. **Kind** person / text / tune; **ID** Person key, Text ID or Zahn no.; **Name or first line**; **Site** Wikidata, Wikipedia (language), IMSLP, CPDL, hymnary.org, Deutsche Biographie or Bach digital; **URL**. Persons are matched to Wikidata by their GND ID; texts by first line against Wikidata items of hymns and chorales (exact after spelling normalisation, or the start of the line where only one text matches), and English texts also by hymnary.org text ID; tunes by hymnary.org tune name. The other links are those on the Wikidata item. Built by build/outlinks.py from build/links/.\n\n## cpdl_settings.csv (core, added 2026-12-01)\nOne row per CPDL page matched to one of our texts. **Text ID**, **First line**; **CPDL page** its title on cpdl.org; **Kind** *text page* (CPDL\'s page for the text, listing every setting) or *setting* (a score); **Composer**, **Catalogue no.** (SWV, BWV, BuxWV … where CPDL\'s title gives it); **URL**. Matched by first line (spelling normalised) against CPDL\'s list of 70,087 page titles of 2026-12-01: same line, or one is the start of the other where only one of our texts begins that way. A setting of a text may use another melody than ours. Built by build/links/cpdl_match.py and build/outlinks.py.\n\n## bach_settings.csv (core, added 2026-12-01)\nOne row per chorale setting by J. S. Bach. **Zahn no.**; **BWV** (cantata/movement as 1.6; 147.6=147.10 where a movement is repeated; *deest* = not in BWV); **Chorale heading** text of the setting (stanza in brackets on the source); **Source** bach-chorales.com "Sortable Index of the Chorales by J.S. Bach", after the NBA III/2.1–2.2 commentaries. 536 settings of 292 tunes.\n\n**Wikidata** (persons.csv, added 2026-12-01): the person\'s Wikidata item, matched by GND ID.\n\n'
UPD = "**Update 2026-12-01 (DATA v96, Zahn master v17):** short-title review — 3 cut-off Carver first lines completed, 2 Julian titles marked duplicates, 1 German line left out of the English list, headings for 16 Zahn tunes as Zahn prints them; and links out: `data/core/outside_links.csv` — 2,646 links from 320 persons, 221 texts and 4 tunes to Wikidata, Wikipedia, IMSLP, CPDL, hymnary.org, Deutsche Biographie and Bach digital (persons matched by GND ID; texts by first line against Wikidata hymn items); `data/core/cpdl_settings.csv` — 1,911 choral settings and 149 text pages on the Choral Public Domain Library (CPDL) for 762 texts, matched by first line; `data/core/bach_settings.csv` — J. S. Bach's chorale settings (BWV) of 292 Zahn tunes, from bach-chorales.com; a Wikidata column in `persons.csv`."
s = open(f, encoding='utf-8').read()
if '## outside_links.csv (core' not in s: s = s.rstrip('\n') + '\n\n' + SEC
open(f, 'w', encoding='utf-8').write(s)
f = f'{R}/README.md'; s = open(f, encoding='utf-8').read()
if '**Update 2026-12-01' not in s: s = s.replace('## ', UPD + '\n\n## ', 1)
open(f, 'w', encoding='utf-8').write(s)
print('ok')
