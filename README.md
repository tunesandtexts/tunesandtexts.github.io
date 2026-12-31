# Tunes and Texts: Lutheran Hymns in German, Scandinavian and English

Release 1.1, 2026-12-26, with later additions (data updated 2026-12-31). DOI: [10.5281/zenodo.25663174](https://doi.org/10.5281/zenodo.25663174) (it always opens the newest release; every release also has its own DOI there). Compiled by John Hutchins.

Built 2026-12-31 from the working database DATA v298, Zahn master v39 and Zahn texts and links v34. Links marked *probable* or *check* may still change in later releases; the changes are listed in `CHANGELOG.md`.

## What this is
A linked index of Lutheran hymn **tunes** and **texts**. The question it answers: *which tune goes with this text, where does the text come from, and is there already a translation?*

- **9,459 tunes**: every melody in Johannes Zahn, *Die Melodien der deutschen evangelischen Kirchenlieder* (6 vols., 1889–1893), with number, source, meter, opening notes and a link to the scan. (9,538 rows in `zahn_tunes.csv`; 79 are marked as duplicate extractions of another row.) Beside them, 685 Nordic melodies.
- **8,157 German texts**: 5,897 from Zahn's register and 2,260 added by this project (37 of them marked as duplicates and kept only for the record), with 11,789 text–tune links from Zahn.
- **7,631 English texts**, 6,481 linked to the text they translate.
- **3,206 Danish, Norwegian and Swedish texts** (Danish 1,748, Swedish 1,063, Norwegian 320, Nynorsk 75), linked to their originals, to tunes in Zahn (1,784 links), to Nordic tunes and to English translations. The hymnals of Thomissøn (1569), Kingo (1699), Pontoppidan (1740), Guldberg (1778) and Landstad (1869) are listed hymn by hymn; for Kingo, Pontoppidan and Landstad also with writer, origin and tune.
- **3,226 texts in other languages**: Finnish 1,200, Icelandic 742, Greenlandic 603, Polish 321, Czech 236, Lithuanian 62, Slovak 58, Spanish 3, Faroese 1.

**No hymn texts are included**: only first lines, authors, translators and sources, as in Julian's *Dictionary of Hymnology*.

## Scope
The index is meant for **Lutheran hymns written up to 1900**, with the same cut-off for every language: the German hymns with Zahn's melodies, their translations, and the hymns first written in Danish, Norwegian, Swedish, Finnish, Icelandic and the other languages of the Lutheran north and east. A few later texts stay where a hymnal of the period prints them or they carry an older tune; folk melodies come in only with a trustworthy source. Beside Zahn's melodies stands the Nordic tune index (685 melodies of the Nordic traditions that are not in Zahn, `data/core/nordic_tunes.csv`).

Originals first written in a Nordic or other non-German language (rows whose relation is '… original', including those marked only probable), by the year the data give for the text (a text with no year but found in a hymnal printed before 1900 counts as up to 1900):

| Language of the original | Up to 1900 | After 1900 | No date |
|---|---|---|---|
| Danish | 983 | 8 | 0 |
| Swedish | 569 | 11 | 0 |
| Icelandic | 472 | 0 | 0 |
| Finnish | 210 | 0 | 0 |
| Norwegian | 83 | 56 | 0 |
| Latin | 2 | 0 | 0 |
| Faroese | 1 | 0 | 0 |

German originals are Zahn's register and the German texts added by this project. On the website, texts at the top of their family are marked *original*; the open links are gathered on its Open questions page.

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
- **Since 2026-12-08** (DATA v99–v298): each batch of additions was checked when it was made, against the source and by a script that looks for links to missing or duplicate texts; matches marked *check* were read again, and the compiler decided the open questions. See `CHANGELOG.md`.
- **QC #4** (2026-12-26, DATA v265, before release 1.0): a random sample of 288 links of every kind, read one by one. Translation links: 202 read, 2 wrong (none of the 92 without a label, 2 of the 110 marked probable). Tune links: 45 read, English links to Danish and Norwegian hymns: 25, links to a scanned page: 16 opened; none wrong. At 95 % confidence at most about 2.5 % of all links are wrong. The writers of 1,501 German hymns were compared with hymnary.org; the differences that a second source confirmed are corrected in DATA v266.

**Not checked, and known to be weaker:**
- Every melody opening in `zahn_tunes.csv` (column 'Melodic incipit') has been compared with the printed page (2026-12-28), mostly by a program, with samples checked by eye. A few single notes may still be wrong, and 22 openings are marked medium in the column 'Confidence', because a sign can be read two ways.
- The 8,747 whole melodies in `zahn_whole_melodies.csv` were read by program and are not checked note by note; only the opening and the final note are. The doubtful places of 2,200 of them were looked at on the page. A random sample of 48 compared with the page showed no mistake, but single notes will be wrong. The melodies not in the table are held back as unsure.
- Most tunes given for Landstad's hymnal of 1869 are marked probable: the hymnal prints no notes, and the tune is taken from the melody books made for it.
- Texts in Finnish, Icelandic, Polish, Czech and Greenlandic have been matched from first lines, credits and hymnal handbooks, not by comparing whole texts.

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
- `index.html`, `assets/`, `site-data/` — the website; `api/` — the data feed, one JSON file per text, tune, Nordic tune and Zahn source (`api/index.json`); `build/` — the scripts that build it.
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
| `data/core/en_texts.csv` | 7,631 | EN Texts |
| `data/core/en_tune_links.csv` | 4,214 | EN-Tune links |
| `data/core/scandinavian_texts.csv` | 3,206 | Scandinavian texts |
| `data/core/scandinavian_tune_links.csv` | 1,884 | Scandinavian–Tune links |
| `data/core/scandinavian_english_links.csv` | 383 | Scandinavian–English links |
| `data/core/de_texts_added.csv` | 2,260 | New DE texts |
| `data/core/becker_psalter_schuetz.csv` | 159 | Becker Psalter (Schütz) |
| `data/core/translators.csv` | 29 | Translators |
| `data/core/hymnal_appearances.csv` | 8,402 | Hymnal appearances |
| `data/core/scandinavian_appearances.csv` | 3,831 | Scandinavian appearances |
| `data/core/other_language_texts.csv` | 3,226 | Other-language texts |
| `data/core/other_language_tune_links.csv` | 1,110 | Other-language–Tune links |
| `data/core/other_language_appearances.csv` | 2,107 | Other-language appearances |
| `data/core/tune_names_to_zahn.csv` | 1,881 | Tune names → Zahn |
| `data/core/tune_evidence.csv` | 531 | Tune evidence |
| `data/sources/breitendich_1764_melodies.csv` | 195 | Breitendich 1764 melodies |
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
| `data/sources/songbook_links.csv` | 88 | Songbook links |
| `data/sources/bielefeldt_1900_melodies.csv` | 272 | Bielefeldt 1900 melodies |
| `data/sources/haeffner_1820_melodies.csv` | 296 | Haeffner 1820 melodies |
| `data/sources/kingo_graduale_1699_melodies.csv` | 47 | Kingo Graduale 1699 melodies |
| `data/sources/koralpsalmboken_1697_melodies.csv` | 29 | Koralpsalmboken 1697 melodies |
| `data/sources/lindeman_1875_melodies.csv` | 180 | Lindeman 1875 melodies |
| `data/sources/layriz_1849_55_melodies.csv` | 610 | Layriz 1849-55 melodies |
| `data/sources/eisenach_1854_melodies.csv` | 98 | Eisenach 1854 melodies |
| `data/sources/tucher_1848_melodies.csv` | 471 | Tucher 1848 melodies |
| `data/sources/schrader_1731_register.csv` | 1,158 | Schrader 1731 register |
| `data/sources/koenig_1738_melodies.csv` | 723 | König 1738 melodies |
| `data/sources/pontoppidan_1740_hymns.csv` | 550 | Pontoppidan 1740 hymns |
| `data/sources/guldberg_1778_hymns.csv` | 438 | Guldberg 1778 hymns |
| `data/sources/kingo_1699_hymns.csv` | 303 | Kingo 1699 hymns |
| `data/sources/landstad_1869_hymns.csv` | 634 | Landstad 1869 hymns |
| `data/sources/thomisson_1569_hymns.csv` | 268 | Thomissøn 1569 hymns |
| `data/sources/landstad_1893_melodies.csv` | 190 | Landstad 1893 melodies |
| `data/sources/cyber_hymnal_tunes.csv` | 349 | Cyber Hymnal tunes |
| `data/work/julian_ocr_check_2026_11_11.csv` | 1,688 | Julian OCR check 2026-11-11 |
| `data/work/meter_check_2026_11_12.csv` | 332 | Meter check 2026-11-12 |
| `data/work/data_issues.csv` | 17 | Data issues |
| `data/work/scandinavian_id_changes.csv` | 175 | Scandinavian ID changes |
| `data/work/en_id_changes.csv` | 26 | EN ID changes |
| `data/work/de_id_changes.csv` | 5 | DE ID changes |
| `data/core/zahn_tunes.csv` | 9,538 | Sheet1 |
| `data/core/zahn_texts.csv` | 5,897 | Texts |
| `data/core/zahn_text_tune_links.csv` | 11,789 | Text-Tune |
| `data/core/nordic_tunes.csv` | 685 | Tunes |
| `data/core/nordic_names_for_zahn_tunes.csv` | 445 | Nordic names for Zahn tunes |
| `data/core/zahn_sources.csv` | 1,585 | (CSV) |
| `data/core/zahn_source_scans.csv` | 575 | (CSV) |
| `data/core/zahn_tune_source_pages.csv` | 4,785 | (CSV) |
| `data/core/zahn_whole_melodies.csv` | 8,747 | (CSV) |

## IDs
- **Tunes:** Zahn number, with Zahn's variant letter (e.g. 4429a).
- **Texts:** DE- (German), DA- (Danish), NO- (Norwegian), SV- (Swedish), FI- (Finnish), IS- (Icelandic), FO- (Faroese), LT- (Lithuanian), KL- (Greenlandic), CS- (Czech: the biblical Czech of the Tranoscius hymnals, which Slovak Lutherans sang into the 20th century), SK- (modern Slovak), PL- (Polish), ES- (Spanish) + number; DE-00001…05897 are Zahn's register; higher numbers were added by this project.
- **English:** EN- + number.

## Method
Data were extracted, read and matched with Claude (an AI model by Anthropic): OCR of registers and melody books, reading of opening notes on scanned pages, matching first lines across languages. Every value records its source; uncertain values are labelled; the compiler reviewed many of the open questions; the rest are marked probable or check (columns "Owner's decision" / "Owner's review …"). Scans are linked, not copied.

## Main sources
Zahn I–VI (1889–1893); Julian, *A Dictionary of Hymnology* (1892; 2nd ed. 1907); Pontoppidan, *Den nye Psalme-Bog* (1740); Breitendich, *Fuldstændig Choral-Bog* (1764); Foltmar (1785); Kingo's hymnal (1833 printing); Guldberg (1779); Berggreen; Lindeman (1873); Belsheim (1876); hymnary.org; the Danish hymnal dataset (lassehjorthmadsen/salmer, MIT License); Hymnologiske Meddelelser (2004) register; Norsk salmebok 1985/2013 and the Kirkemøtet 2012 registers; GGG indexes; Matthew Carver's Hymnoglypt translations; the ELH Handbook; the Chorale Book for England (1863); the Free Lutheran Chorale-Book (Neuendorf); the Finnish hymnal of 1986 with the virsikirja.fi notes on its originals (Väinölä); the Cithara Sanctorum (1952 edition, via hymnary.org); the Evanjelický spevník; the Czech Evangelický zpěvník (2021). Full list with terms and credit lines: `SOURCES.md`.

## License
**CC0 1.0** for this project's own contributions: IDs, links, decisions, corrections and readings. Values drawn from the listed sources (first lines, register entries, attributions) remain subject to those sources' terms; see `SOURCES.md`. Please credit the sources you use.

## Quality notes
Rows whose 'First-line QC (2026-11-13)' starts with NOT … are kept for the record but are not hymn first lines; leave them out of first-line searches. In `zahn_tunes.csv`, 'Zahn no.' is Zahn's number (the ID) and 'Sort key' is only for ordering. In `zahn_text_tune_links.csv` the corrected composer and year come from Zahn master v16 (after the QC re-reading of the composer fills). German texts marked DUPLICATE in `de_texts_added.csv` name the Zahn text that replaces them; no link uses them. For the Czech texts the German original is usually the compiler's identification from the Czech first line and the author credit (marked probable), because the Czech and Slovak hymnals do not name the originals.

## How to cite
Hutchins, John (comp.). *Tunes and Texts: Lutheran Hymns in German, Scandinavian and English*, release 1.1 (2026-12-26). https://doi.org/10.5281/zenodo.25663174

## Corrections
Corrections and objections are welcome, especially from the sources listed in `SOURCES.md`: use **Suggest a correction** on any page of the site, open an issue on this repository, or write to jhutchns@gmail.com.
