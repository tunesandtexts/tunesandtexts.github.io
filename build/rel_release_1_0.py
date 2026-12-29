"""2026-12-26: turn the release export into release 1.0. Runs last, after rel_readme_v79 (which still writes the long 0.9 README).
 - README.md: short; counts taken from the CSVs; the dated list of changes moves to CHANGELOG.md; citation with the DOI.
 - CHANGELOG.md: releases first, then the changes from 0.9 to 1.0, then the versions of the working database.
 - DATA_DICTIONARY.md, SOURCES.md: wording; CITATION.cff and LICENSE are added.
Usage: python3 rel_release_1_0.py <release dir> <repo dir> <date> <DATA version> <master version> <texts version>"""
import sys, re, csv, json, shutil, collections, os
R, REPO, DATE, DV, MV, TV = sys.argv[1:7]
VER, DOI, RDATE, RDV = '1.1', '10.5281/zenodo.25663174', '2026-12-26', '271'   # the published release; later data updates keep it and add a 'since' line. The DOI is Zenodo's DOI for all versions (it opens the newest), so it never changes
SINCE = json.load(open(os.path.join(REPO, 'build', 'since_release.json'), encoding='utf-8'))   # [[date, DATA version, text], ...], newest first
TITLE = 'Tunes and Texts: Lutheran Hymns in German, Scandinavian and English'
rd = lambda n: list(csv.DictReader(open(f'{R}/data/core/{n}', encoding='utf-8-sig')))
get = lambda f: open(f'{R}/{f}', encoding='utf-8').read()
def put(f, s): open(f'{R}/{f}', 'w', encoding='utf-8').write(s)
n = lambda x: f'{x:,}'
s = get('README.md')
sec = lambda name: re.search(r'## ' + re.escape(name) + r'\n(.*?)(?=\n## |\Z)', s, re.S).group(1).strip('\n')
sc, ol, de, zt, en = rd('scandinavian_texts.csv'), rd('other_language_texts.csv'), rd('de_texts_added.csv'), rd('zahn_tunes.csv'), rd('en_texts.csv')
C = collections.Counter(r['Text ID'][:2] for r in sc + ol)
L = collections.Counter(r['Language'] for r in sc)
dup = sum('DUPLICATE' in r['Status'] for r in de); dt = sum(1 for r in zt if (r.get('Duplicate of row') or '').strip())
enl = sum(bool(r['Translated from (DE ID)'].strip()) for r in en); nt = len(rd('nordic_tunes.csv')); ztx = len(rd('zahn_texts.csv'))
live = lambda f: sum(not r['Status'].upper().startswith('REJECTED') for r in rd(f))
recent = sec('Recent changes').replace('\nEvery version of the working database is listed in `CHANGELOG.md`.', '').strip()
assert recent.count('\n- ') > 50
scope = sec('Scope').replace("Release 1.0 aims to cover **Lutheran hymns written up to 1900**", "The index is meant for **Lutheran hymns written up to 1900**")
assert 'is meant for' in scope
what = f"""A linked index of Lutheran hymn **tunes** and **texts**. The question it answers: *which tune goes with this text, where does the text come from, and is there already a translation?*

- **{n(len(zt) - dt)} tunes**: every melody in Johannes Zahn, *Die Melodien der deutschen evangelischen Kirchenlieder* (6 vols., 1889–1893), with number, source, meter, opening notes and a link to the scan. ({n(len(zt))} rows in `zahn_tunes.csv`; {dt} are marked as duplicate extractions of another row.) Beside them, {n(nt)} Nordic melodies.
- **{n(ztx + len(de))} German texts**: {n(ztx)} from Zahn's register and {n(len(de))} added by this project ({dup} of them marked as duplicates and kept only for the record), with {n(len(rd('zahn_text_tune_links.csv')))} text–tune links from Zahn.
- **{n(len(en))} English texts**, {n(enl)} linked to the text they translate.
- **{n(len(sc))} Danish, Norwegian and Swedish texts** (Danish {n(L['Danish'])}, Swedish {n(L['Swedish'])}, Norwegian {n(L['Norwegian'])}, Nynorsk {n(L['Nynorsk'])}), linked to their originals, to tunes in Zahn ({n(live('scandinavian_tune_links.csv'))} links), to Nordic tunes and to English translations. The hymnals of Thomissøn (1569), Kingo (1699), Pontoppidan (1740), Guldberg (1778) and Landstad (1869) are listed hymn by hymn; for Kingo, Pontoppidan and Landstad also with writer, origin and tune.
- **{n(len(ol))} texts in other languages**: Finnish {n(C['FI'])}, Icelandic {n(C['IS'])}, Greenlandic {n(C['KL'])}, Polish {n(C['PL'])}, Czech {n(C['CS'])}, Lithuanian {n(C['LT'])}, Slovak {n(C['SK'])}, Spanish {n(C['ES'])}, Faroese {n(C['FO'])}.

**No hymn texts are included**: only first lines, authors, translators and sources, as in Julian's *Dictionary of Hymnology*."""
cite = f"Hutchins, John (comp.). *{TITLE}*, release {VER} ({RDATE}). https://doi.org/{DOI}"
folders = sec('Folders')
new = f"""# {TITLE}

Release {VER}, {RDATE}{', with later additions (data updated ' + DATE + ')' if DV != RDV else ''}. DOI: [{DOI}](https://doi.org/{DOI}) (it always opens the newest release; every release also has its own DOI there). Compiled by John Hutchins.

Built {DATE} from the working database DATA v{DV}, Zahn master v{MV} and Zahn texts and links v{TV}. Links marked *probable* or *check* may still change in later releases; the changes are listed in `CHANGELOG.md`.

## What this is
{what}

## Scope
{scope}

## How sure is each link?
{sec('How sure is each link?')}

## How it was checked
{sec('How it was checked')}

## Folders
{folders}

## IDs
{sec('IDs')}

## Method
{sec('Method')}

## Main sources
{sec('Main sources')}

## License
{sec('License')}

## Quality notes
{sec('Quality notes')}

## How to cite
{cite}

## Corrections
{sec('Corrections')}
"""
_wm = len(rd('zahn_whole_melodies.csv'))
new = new.replace("because a sign can be read two ways.\n", "because a sign can be read two ways.\n- The " + n(_wm) + " whole melodies in `zahn_whole_melodies.csv` were read by program and are not checked note by note; only the opening and the final note are. The doubtful places of 2,200 of them were looked at on the page. A random sample of 48 compared with the page showed no mistake, but single notes will be wrong. The melodies not in the table are held back as unsure.\n", 1)
assert 'whole melodies in `zahn_whole_melodies.csv`' in new
put('README.md', new)
_ln = lambda L: '\n'.join(f'- **{a} (DATA v{b}):** {t}' for a, b, t in L) + '\n\n'
_new = [x for x in SINCE if int(x[1]) > int(RDV)]; _old = [x for x in SINCE if int(x[1]) <= int(RDV)]
since = ('## Since release ' + VER + '\n' + _ln(_new) if _new else '') + '## From 1.0 to 1.1\n' + _ln(_old)
c = get('CHANGELOG.md'); body = c.split('# Changelog (DATA versions)', 1)[1].strip()
put('CHANGELOG.md', f"""# Changelog

## Releases
- **1.1 (2026-12-26, DATA v271):** corrections, with some additions: wrong dates and writers, 116 Finnish, Icelandic and Polish hymns whose origin was open, the years of about 1,900 English translations, doubles in the English list, and 48 hymns from Matthew Carver's Hymnoglypt.
- **1.0 (2026-12-26, DATA v266):** first release with a DOI (10.5281/zenodo.25663175). Since 0.9: the Danish, Norwegian and Swedish texts grew from 1,106 to 3,206 and the other languages to 3,225; the hymnals of Thomissøn 1569, Kingo 1699, Pontoppidan 1740, Guldberg 1778 and Landstad 1869 were worked through hymn by hymn; a Nordic tune index of {n(nt)} melodies; links to scanned pages; English translations shown on the pages of Danish and Norwegian hymns; a last accuracy check over the whole data.
- **0.9 (2026-11-20, provisional):** sent out for review.

{since}## From 0.9 to 1.0
{recent}

## Versions of the working database
{body}
""")
d = get('DATA_DICTIONARY.md')
d = d.replace('release 0.9 (provisional, under review)', f'release {VER}')
d = re.sub(r'Generated \S+ from the 0\.9 CSV export \(DATA v\d+, Zahn tune master v\d+, Zahn texts and links v\d+;', f'Generated from the CSV files of release {VER}{' with later additions' if DV != RDV else ''} (DATA v{DV}, Zahn tune master v{MV}, Zahn texts and links v{TV};', d)
d = d.replace('higher DE numbers added by us — provisional unless a source is given', 'higher DE numbers added by this project')
put('DATA_DICTIONARY.md', d)
q = get('SOURCES.md').replace('**Provisional (0.9).** The actions', '**Audit.** The actions')
put('SOURCES.md', q)
cff = f'''cff-version: 1.2.0
message: "If you use this dataset, please cite it with its release number and DOI."
title: "{TITLE}"
version: "{VER}"
doi: {DOI}
date-released: {RDATE}
type: dataset
authors:
  - family-names: Hutchins
    given-names: John
license: CC0-1.0
url: "https://tunesandtexts.github.io/"
repository-code: "https://github.com/tunesandtexts/tunesandtexts.github.io"
'''
put('CITATION.cff', cff); shutil.copy(f'{REPO}/LICENSE', f'{R}/LICENSE'); shutil.copy(f'{R}/CITATION.cff', f'{REPO}/CITATION.cff')
for f in ('README.md', 'DATA_DICTIONARY.md', 'SOURCES.md', 'CITATION.cff'):
    t = get(f); bad = re.findall(r'.{0,40}(?:0\.9 |\(0\.9\)|under review).{0,30}', t); print(f, len(t), 'old wording:', bad)
