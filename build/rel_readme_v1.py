"""README top, rewritten for readers (2026-12-04, wording clean-up): a two-sentence status, a dated list of
recent changes, and the quality-control detail moved into its own short section. Idempotent: run after
rel_docs_patch and again after rel_postpatch_v2 (which re-adds the old 'New in this build' / 'Update' lines).
Usage: python3 rel_readme_v1.py <release dir> <DATA v> <master v> <texts v> <date>"""
import sys, re
R, DV, MV, TV, DATE = sys.argv[1:6]
f = f'{R}/README.md'; s = open(f, encoding='utf-8').read()
head = f"""# Tunes and Texts: Lutheran Hymns in German, Scandinavian and English

Release 0.9, provisional and under review: built {DATE} from the working database DATA v{DV}, Zahn master v{MV} and Zahn texts and links v{TV}. Links marked *probable* or *check* may still change. The sources it draws on have been invited to send corrections; release 1.0, with a DOI, follows the review.

Compiled by John Hutchins.

## Recent changes
- **2026-12-12, charts:** a new Charts page (how hymns moved between languages, who translated whom, translation coverage by German author, a map of where the tunes were first printed, the meter landscape, which hymnals share which hymns, the most printed hymns); a "Life in print" chart on tune pages, and "In the hymnals, over time" and "A hymn's journey" on hymn pages. Drawn in the browser from the site data and `site-data/viz.json` (`build/viz/viz_data.py`); D3 and the map outlines are in `assets/vendor/`.
- **2026-12-04 (DATA v98):** accents restored on 234 Czech first lines, which came from hymnary.org without diacritics; 21 lines that were misread in that source are marked for checking against the print.
- **2026-12-01 (DATA v97, Zahn master v17, Zahn texts v13):** 3 cut-off first lines of Matthew Carver's translations completed; 2 titles from Julian marked as duplicates; a German line taken out of the English list; headings for 16 Zahn tunes as Zahn prints them; notes in brackets moved out of 191 first lines (Zahn's *weltl.* is now a secular-song mark).
- **2026-12-01, links out:** `data/core/outside_links.csv` (2,646 links from 320 people, 221 texts and 4 tunes to Wikidata, Wikipedia, IMSLP, CPDL, hymnary.org, Deutsche Biographie and Bach digital); `data/core/cpdl_settings.csv` (1,911 choral settings and 149 text pages on the Choral Public Domain Library, for 762 texts); `data/core/bach_settings.csv` (J. S. Bach's settings of 292 Zahn tunes, from bach-chorales.com); a Wikidata column in `persons.csv`.
- **2026-11-23:** `data/core/persons.csv` (377 authors, translators and composers with dates and GND/VIAF IDs) and `data/core/text_guidance.csv` (place in the family tree, own or borrowed tune, copyright guidance); German and Danish first lines spell- and OCR-checked.

Every version of the working database is listed in `CHANGELOG.md`.

"""
qc = """## How it was checked
- **QC #2** (2026-11-14 to 11-19): seeded random samples in 16 batches, one per way the data were made. A batch passed at no more than 1 serious error in 60 or more rows; every error found was fixed and looked for wherever else it could occur.
- **QC #3** (2026-11-20): an automated check of every row, a full read of the latest changes, and a 500-row random sample with 1 serious error, so the serious-error rate is at most about 1 % at 95 % confidence. That error and 25 mislabelled rows found by the sweep were fixed.
- **Last additions** (DATA v89): Finnish melodies re-read from the hymnal's printed music and Czech links checked against the Evangelický zpěvník 2021; 2 serious errors found and fixed in DATA v90.

"""
i = s.index('## What this is')
s = head + s[i:]
if '## How it was checked' not in s:
    s = s.replace('## Method', qc + '## Method', 1)
s = re.sub(r'release 0\.9 \(provisional, \d{4}-\d{2}-\d{2}\)', f'release 0.9 (provisional, {DATE})', s)
open(f, 'w', encoding='utf-8').write(s)
print('README top rewritten')
