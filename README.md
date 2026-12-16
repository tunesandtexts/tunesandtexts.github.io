# Tunes and Texts: Lutheran Hymns in German, Scandinavian and English

Release 0.9, provisional and under review: built 2026-12-16 from the working database DATA v207, Zahn master v17 and Zahn texts and links v18. Links marked *probable* or *check* may still change. The sources it draws on have been invited to send corrections; release 1.0, with a DOI, follows the review.

Compiled by John Hutchins.

## Recent changes
- **2026-12-16 (DATA v207):** 30 more melodies in Kingo's *Graduale* (1699) linked from their tunes' pages (47 in all), from the book's register read on the page images.
- **2026-12-16 (DATA v206):** page links for 100 hymns in Andreas Hauge's *Psalmebog til Kirke- og Huus-Andagt* (Skien 1863, HathiTrust).
- **2026-12-16 (DATA v205):** HathiTrust page links for the Swedish hymnal of 1819 (Rock Island 1885 printing; 130 rows) and Landstad's *Kirkesalmebog* (Bergen 1899 copy; 183 rows, incl. the 1869 numbers).
- **2026-12-16 (DATA v204):** links from 2,580 rows to the hymn's page in a public-domain scan or text: the Finnish hymnals of 1886 and 1701 (each hymn's text on koraali.fi), the Icelandic *Sálmabók* (1899 printing, HathiTrust), Heczko's Polish *Kancjonał* and the Greenlandic *Tuksiautit* (1818), and Landstad's *Kirkesalmebog* with Blix's *Nokre Salmar* ([1893], with three-part settings), the last three uploaded by the compiler to archive.org. `data/sources/songbook_links.csv` now also lists scans found on HathiTrust for the Swedish hymnal of 1819, the Norwegian Synod's hymnal (1903),.
- **2026-12-15 (DATA v203):** 12 more of the hymns the *Sálmabók* of 1886 marks as translated now name their original (5 German, 5 Danish, 2 English, e.g. *Lobe den Herren*, *Wenn mein Stündlein vorhanden ist*, *Abide with me*), each marked *probable*.
- **2026-12-15 (DATA v202):** the Icelandic *Sálmabók* of 1886 (1899 printing): 171 hymns already in the data now show this book among their hymnals, and 466 more Icelandic texts were added from its first-line index — 266 Icelandic originals and 200 hymns the book marks as translated (20 with the German or Danish original named; the rest still to identify).
- **2026-12-14 (DATA v196–v201):** texts of German origin in three more languages, from books shared by a reader: Polish (PL-) from Heczko's *Kancjonał* (Cieszyn, 16th ed. [1914?]), taking only the hymns the book itself marks as translated from German; Lithuanian (LT-) from Bretkūnas's *Giesmes Duchaunas* (1589), the hymns translated from the German *Geistliche Lieder* and those reprinted from Mažvydas that follow a German hymn; and Greenlandic (KL-) from the Moravian hymnal *Tuksiautit* (Gnadau 1818), which prints the German hymn or stanza each hymn renders. German originals named from the books' own marks are *probable*; the Greenlandic headings were read by OCR, and about 85 hymns are still to add.
- **2026-12-14 (DATA v195):** tune pages now also link to the page that prints the tune in Berggreen's four-voice *Melodier* (1st ed., 1853), Bielefeldt's *Melodier til Psalmebog for Kirke og Hjem* (1900), Haeffner's *Svensk Choralbok* (1820) and Kingo's *Gradual* (1699), all public-domain scans on archive.org. Melody-by-melody page indexes of the first three books (`data/sources/bielefeldt_1900_melodies.csv`, `haeffner_1820_melodies.csv`, and the Berggreen columns of `berggreen_origins.csv`) and 17 melodies of the Gradual (`kingo_graduale_1699_melodies.csv`); a melody is tied to a Zahn tune only by name through data we already held, or where its opening was read, and every such tie is marked *probable*.
- **2026-12-14 (DATA v194):** links to the page in a public-domain scan for 1,211 rows of six Danish and Norwegian books: Pontoppidan 1740, Breitendich 1764, Guldberg 1779, Belsheim 1876, Foltmar 1785 and Kingo's hymnal (column 'Scan page (link, 2026-12-14)'). The scans are on archive.org, nb.no and Google Books, and each page rule was checked on the page images. `data/sources/songbook_links.csv` lists the 78 hymnals and chorale books our tables cite: full title, public-domain status, scan, how its page links work, and whether it can be a source of settings (only public-domain books that print music). Tune pages now link to the page of Breitendich (1764) or Foltmar (1785) that prints the tune.
- **2026-12-14 (DATA v191–v193):** Den Danske Salmebog (1953) matched to 721 Danish rows (credit line and melody heading); 36 duplicate Danish rows merged; 259 rows dated earlier from its credits.
- **2026-12-08 to 12-12 (DATA v99–v190, Zahn texts v18):** Danish, Norwegian and Swedish texts grew from 1,106 to 3,025 rows (Swedish hymnals of 1695 and 1819, the Danish Reformation hymnals, Norwegian-American and Danish-American hymnals), and other-language texts from 475 to 1,783 (Finnish hymnals of 1701 and 1886, Icelandic). Every text now has its earliest known year, with what kind of year it is and its source. German texts were checked against Fischer's Kirchenlieder-Lexicon, Fischer–Tümpel, Wackernagel, Koch and König (1738).
- **2026-12-12, charts:** a new Charts page (how hymns moved between languages, who translated whom, translation coverage by German author, a map of where the tunes were first printed, the meter landscape, which hymnals share which hymns, the most printed hymns); a "Life in print" chart on tune pages, and "In the hymnals, over time" and "A hymn's journey" on hymn pages. Drawn in the browser from the site data and `site-data/viz.json` (`build/viz/viz_data.py`); D3 and the map outlines are in `assets/vendor/`.
- **2026-12-04 (DATA v98):** accents restored on 234 Czech first lines, which came from hymnary.org without diacritics; 21 lines that were misread in that source are marked for checking against the print.
- **2026-12-01 (DATA v97, Zahn master v17, Zahn texts v13):** 3 cut-off first lines of Matthew Carver's translations completed; 2 titles from Julian marked as duplicates; a German line taken out of the English list; headings for 16 Zahn tunes as Zahn prints them; notes in brackets moved out of 191 first lines (Zahn's *weltl.* is now a secular-song mark).
- **2026-12-01, links out:** `data/core/outside_links.csv` (2,646 links from 320 people, 221 texts and 4 tunes to Wikidata, Wikipedia, IMSLP, CPDL, hymnary.org, Deutsche Biographie and Bach digital); `data/core/cpdl_settings.csv` (1,911 choral settings and 149 text pages on the Choral Public Domain Library, for 762 texts); `data/core/bach_settings.csv` (J. S. Bach's settings of 292 Zahn tunes, from bach-chorales.com); a Wikidata column in `persons.csv`.
- **2026-11-23:** `data/core/persons.csv` (377 authors, translators and composers with dates and GND/VIAF IDs) and `data/core/text_guidance.csv` (place in the family tree, own or borrowed tune, copyright guidance); German and Danish first lines spell- and OCR-checked.

Every version of the working database is listed in `CHANGELOG.md`.

## What this is
A linked index of Lutheran hymn **tunes** and **texts**:
- **9,538 tunes** — every melody in Johannes Zahn, *Die Melodien der deutschen evangelischen Kirchenlieder* (6 vols., 1889–1893), with its Zahn number, source, meter and opening notes, and a link to the scan of the tune.
- **German texts** — 5,897 from Zahn's text register (DE-00001…DE-05897) and 2,079 added by this project (DE-05898…DE-07995; 33 of them are marked DUPLICATE of a Zahn text and kept only for the record), each with the tunes it is sung to (11,789 text–tune links from Zahn).
- **7,388 English texts** (first lines), 6,229 linked to the German (or Latin) text they translate, and to Zahn tunes (3,980 English–tune links).
- **3,025 Danish, Norwegian and Swedish texts** (Danish 1,565, Swedish 1,062, Norwegian 398), linked to their German originals and to Zahn tunes (1,003 links; more tunes in the column 'Nordic tune(s)'), including the whole of Pontoppidan's *Den nye Psalme-Bog* (1740) checked against Breitendich's melody book (1764).
- **1,783 Finnish, Icelandic, Czech, Slovak and other texts**: Finnish (FI-, 1,200: the hymnals of 1701, 1886 and 1986), Icelandic (IS-, 276), biblical-Czech translations of the Tranoscius tradition from the Cithara Sanctorum (CS-, 236) and their modern Slovak forms from the Evanjelický spevník (SK-, 58), and a few Polish (PL-, 10), Spanish (ES-, 2) and Faroese (FO-, 1) texts.

The question it answers: *which tune goes with this text, where does the text come from, and is there already a translation?*

**No hymn texts are included** — only first lines, authors/translators and sources, as in Julian's *Dictionary of Hymnology* and hymnary.org.

## Website
**https://tunesandtexts.github.io/** — search any first line, follow a hymn's family of translations from the German original, see each Zahn tune's opening notes with a link to the scan, search by melody, and compare two hymnals. A *Scholar view* switch shows the sources, evidence tags and reasoning on every line.

The site is static (no server): `index.html`, `assets/` and `site-data/`, which is built from `data/core/` by `build/build_site_data.py`. To rebuild after a data change:

```
python3 build/build_site_data.py . site-data
python3 build/viz/viz_data.py                        # charts: map and tunes' life in print
python3 build/build_repo.py <release folder> .   # only when a new release export replaces data/
```

To try it locally: `python3 -m http.server` in this folder, then open http://localhost:8000/.

## Folders
- `data/core/` — the database proper.
- `downloads/` — every table in one Excel workbook.
- `index.html`, `assets/`, `site-data/` — the website; `build/` — the scripts that build it.
- `data/sources/` — one table per source that was read (melody books, registers, handbooks, Julian). These are the evidence behind the core links.
- `data/work/` — check logs and ID changes.
- `DATA_DICTIONARY.md` — every file and column, with fill counts, an example and the meaning.
- `CHANGELOG.md` — what changed in each version of the working database.
- `manifest.json` — file list with row and column counts.
- `SOURCES.md` — every source, what was taken from it, its terms and the credit line; required notices (hymnary.org, the MIT-licensed salmer dataset, Matthew Carver).
- `SOURCE_AUDIT.csv` — the same as a table, with the risk and the action taken for each source (all settled 2026-11-19).
- `TRIMS.csv` — columns left out of this export because they were copied whole from a compilation.

All files are UTF-8 CSV. A column ending in **URL** holds the link that the spreadsheet cell to its left carried (Zahn scan, hymnary.org page, Julian page).

| File | Rows | From sheet |
|---|---|---|
| `data/core/en_texts.csv` | 7,388 | EN Texts |
| `data/core/en_tune_links.csv` | 3,980 | EN-Tune links |
| `data/core/scandinavian_texts.csv` | 3,025 | Scandinavian texts |
| `data/core/scandinavian_tune_links.csv` | 1,003 | Scandinavian–Tune links |
| `data/core/scandinavian_english_links.csv` | 277 | Scandinavian–English links |
| `data/core/de_texts_added.csv` | 2,079 | New DE texts |
| `data/core/becker_psalter_schuetz.csv` | 159 | Becker Psalter (Schütz) |
| `data/core/translators.csv` | 29 | Translators |
| `data/core/hymnal_appearances.csv` | 7,906 | Hymnal appearances |
| `data/core/scandinavian_appearances.csv` | 2,202 | Scandinavian appearances |
| `data/core/other_language_texts.csv` | 3,142 | Other-language texts |
| `data/core/other_language_tune_links.csv` | 624 | Other-language–Tune links |
| `data/core/other_language_appearances.csv` | 2,024 | Other-language appearances |
| `data/core/tune_names_to_zahn.csv` | 1,783 | Tune names → Zahn |
| `data/core/tune_evidence.csv` | 531 | Tune evidence |
| `data/sources/breitendich_1764_melodies.csv` | 194 | Breitendich 1764 melodies |
| `data/sources/breitendich_cross_references.csv` | 280 | Breitendich cross-references |
| `data/sources/foltmar_1785_melodies.csv` | 93 | Foltmar 1785 melodies |
| `data/sources/foltmar_1785_register.csv` | 301 | Foltmar 1785 register |
| `data/sources/lindeman_1873_older_melodies.csv` | 77 | Lindeman 1873 older melodies |
| `data/sources/belsheim_1876.csv` | 156 | Belsheim 1876 |
| `data/sources/belsheim_1876_tunes.csv` | 94 | Belsheim 1876 – tunes |
| `data/sources/berggreen_origins.csv` | 143 | Berggreen origins |
| `data/sources/kingo_hymnal_melody_lines.csv` | 59 | Kingo hymnal melody lines |
| `data/sources/guldberg_1779_melody_lines.csv` | 159 | Guldberg 1779 melody lines |
| `data/sources/pontoppidan_1740_check.csv` | 550 | Pontoppidan 1740 check |
| `data/sources/pontoppidan_1740_breitendich.csv` | 189 | Pontoppidan – Breitendich |
| `data/sources/neuendorf_translations.csv` | 70 | Neuendorf translations |
| `data/sources/hm_2004_register.csv` | 432 | HM 2004 register |
| `data/sources/chorale_book_1863.csv` | 190 | Chorale Book 1863 |
| `data/sources/elh_handbook.csv` | 646 | ELH Handbook |
| `data/sources/elh_handbook_tunes.csv` | 413 | ELH Handbook tunes |
| `data/sources/elhb_1911_tunes.csv` | 601 | ELHB 1911 tunes |
| `data/sources/julian_article_rows.csv` | 2,936 | Julian article rows |
| `data/sources/hymnoglypt_left_out.csv` | 72 | Hymnoglypt left out |
| `data/sources/norsk_salmebok_1985.csv` | 106 | Norsk salmebok 1985 |
| `data/sources/n13_versemaal_haavik.csv` | 190 | N13 versemål (Haavik) |
| `data/sources/n13_german_authors_km_2012.csv` | 83 | N13 German authors (KM 2012) |
| `data/sources/troens_rare_klenodie_1894.csv` | 355 | Troens rare Klenodie 1894 |
| `data/sources/songbook_links.csv` | 83 | Songbook links |
| `data/sources/bielefeldt_1900_melodies.csv` | 272 | Bielefeldt 1900 melodies |
| `data/sources/haeffner_1820_melodies.csv` | 296 | Haeffner 1820 melodies |
| `data/sources/kingo_graduale_1699_melodies.csv` | 47 | Kingo Graduale 1699 melodies |
| `data/work/julian_ocr_check_2026_11_11.csv` | 1,688 | Julian OCR check 2026-11-11 |
| `data/work/meter_check_2026_11_12.csv` | 332 | Meter check 2026-11-12 |
| `data/work/data_issues.csv` | 17 | Data issues |
| `data/work/scandinavian_id_changes.csv` | 149 | Scandinavian ID changes |
| `data/work/en_id_changes.csv` | 26 | EN ID changes |
| `data/work/de_id_changes.csv` | 1 | DE ID changes |
| `data/core/zahn_tunes.csv` | 9,538 | Sheet1 |
| `data/core/zahn_texts.csv` | 5,897 | Texts |
| `data/core/zahn_text_tune_links.csv` | 11,789 | Text-Tune |

## IDs
- **Tunes:** Zahn number, with Zahn's variant letter (e.g. 4429a).
- **Texts:** DE- (German), DA- (Danish), NO- (Norwegian), SV- (Swedish), FI- (Finnish), IS- (Icelandic), FO- (Faroese), LT- (Lithuanian), KL- (Greenlandic), CS- (Czech: the biblical Czech of the Tranoscius hymnals, which Slovak Lutherans sang into the 20th century), SK- (modern Slovak), PL- (Polish), ES- (Spanish) + number; DE-00001…05897 are Zahn's register; higher numbers were added by this project.
- **English:** EN- + number.

## How sure is each link?
Every link carries a status and the evidence it rests on:
- **confirmed** — checked against the source itself (e.g. the printed page or the notes on the page), or two independent sources agree.
- **probable** — one source, or a reading that is very likely but not certain. Shown on purpose, with its evidence.
- **check** — needs a look.
- **structural** — implied by another link.
- **REJECTED** — a link once made and later disproved; kept with the reason and the old value (`REJECTED (who, date: why) | was: …`).

Evidence tags for links taken from Julian: **PR** printed page (certain), **SC/JV** Julian's scanned text (probable), **KN** compiler's/Claude's judgement only (probable). Decisions by the compiler are marked "owner" with a date.

## How it was checked
- **QC #2** (2026-11-14 to 11-19): seeded random samples in 16 batches, one per way the data were made. A batch passed at no more than 1 serious error in 60 or more rows; every error found was fixed and looked for wherever else it could occur.
- **QC #3** (2026-11-20): an automated check of every row, a full read of the latest changes, and a 500-row random sample with 1 serious error, so the serious-error rate is at most about 1 % at 95 % confidence. That error and 25 mislabelled rows found by the sweep were fixed.
- **Last additions** (DATA v89): Finnish melodies re-read from the hymnal's printed music and Czech links checked against the Evangelický zpěvník 2021; 2 serious errors found and fixed in DATA v90.
- **Since 2026-12-08** (DATA v99–v194): each batch of additions was checked when it was made, against the source and by a script that looks for links to missing or duplicate texts; matches marked *check* were read again, and the compiler decided the open questions. See `CHANGELOG.md`.

## Method
Data were extracted, read and matched with Claude (an AI model by Anthropic): OCR of registers and melody books, reading of opening notes on scanned pages, matching first lines across languages. Every value records its source; uncertain values are labelled; the compiler reviewed the open questions and decided them (columns "Owner's decision" / "Owner's review …"). Scans are linked, not copied.

## Main sources
Zahn I–VI (1889–1893); Julian, *A Dictionary of Hymnology* (1892; 2nd ed. 1907); Pontoppidan, *Den nye Psalme-Bog* (1740); Breitendich, *Fuldstændig Choral-Bog* (1764); Foltmar (1785); Kingo's hymnal (1833 printing); Guldberg (1779); Berggreen; Lindeman (1873); Belsheim (1876); hymnary.org; the Danish hymnal dataset (lassehjorthmadsen/salmer, MIT License); Hymnologiske Meddelelser (2004) register; Norsk salmebok 1985/2013 and the Kirkemøtet 2012 registers; GGG indexes; Matthew Carver's Hymnoglypt translations; the ELH Handbook; the Chorale Book for England (1863); the Free Lutheran Chorale-Book (Neuendorf); the Finnish hymnal of 1986 with the virsikirja.fi notes on its originals (Väinölä); the Cithara Sanctorum (1952 edition, via hymnary.org); the Evanjelický spevník; the Czech Evangelický zpěvník (2021). Full list with terms and credit lines: `SOURCES.md`.

## License
**CC0 1.0** for this project's own contributions: IDs, links, decisions, corrections and readings. Values drawn from the listed sources (first lines, register entries, attributions) remain subject to those sources' terms; see `SOURCES.md`. Please credit the sources you use.

## Quality notes
Rows whose 'First-line QC (2026-11-13)' starts with NOT … are kept for the record but are not hymn first lines; leave them out of first-line searches. In `zahn_tunes.csv`, 'Zahn no.' is Zahn's number (the ID) and 'Sort key' is only for ordering. In `zahn_text_tune_links.csv` the corrected composer and year come from Zahn master v16 (after the QC re-reading of the composer fills). German texts marked DUPLICATE in `de_texts_added.csv` name the Zahn text that replaces them; no link uses them. For the Czech texts the German original is usually the compiler's identification from the Czech first line and the author credit (marked probable), because the Czech and Slovak hymnals do not name the originals.

## How to cite
Hutchins, John (comp.). *Tunes and Texts: Lutheran Hymns in German, Scandinavian and English*, release 0.9 (provisional, 2026-12-16). Please cite the release number; a DOI will be given with release 1.0.

## Corrections
Corrections and objections are welcome, especially from the sources listed in `SOURCES.md`: use **Suggest a correction** on any page of the site, open an issue on this repository, or write to jhutchns@gmail.com.
