# Release and site build (as run 2026-12-16, DATA v215)

From a working folder holding the DATA, Master and Zahn-texts workbooks, the previous release folder (`old/`) and this repo (`repo/`):

```
python3 repo/build/rel_export_v9.py rel DATA.xlsx Master_File_linked_v17.xlsx Zahn_texts_and_links_v18.xlsx
python3 <scripts>/2026-11-20_release_0.9_finish_v4.py rel Master_File_linked_v17.xlsx
cp old/README.md old/SOURCES.md old/SOURCE_AUDIT.csv rel/
python3 repo/build/rel_nordic_sources_v1.py rel /mnt/user-data/uploads/Zahn/Nordic_tune_index_v5.xlsx /mnt/user-data/uploads/Zahn/sources/zahn_vol6_sources_linked_2026-12-16.csv
python3 repo/build/rel_dictionary_v14.py rel old/DATA_DICTIONARY.md
python3 repo/build/rel_postpatch_v2.py rel 18 2026-12-16
python3 repo/build/rel_readme_v17.py rel 215 17 18 2026-12-16
python3 repo/build/rel_sources_v2.py rel
(cd repo && python3 build/build_site_data.py ../rel site-data)      # + settings_pages.py (tune pages → chorale-book pages)
python3 repo/build/rel_extras_v3.py rel repo/site-data
python3 repo/build/rel_settings_pages_v1.py rel repo/site-data
python3 repo/build/rel_readme_v17.py rel 215 17 18 2026-12-16
python3 repo/build/rel_checks_v8.py rel                              # must end PROBLEMS 0
zip the release folder
(cd repo && python3 build/build_repo.py ../rel . && python3 build/viz/viz_data.py && python3 build/api_feed.py .)
```

Changes on 2026-12-14: Icelandic (IS-) and Faroese (FO-) texts are now languages of their own on the site; the authority list also matches the
full-name credit forms that DATA v186–v190 brought in (`authority.py`); tune pages list pages of public-domain chorale books
(`settings_pages.py`, `tunelinks.json` key `pg`, shown in the "Settings and outside links" box).

Changes in the afternoon build (DATA v195): `settings_pages.py` v2 also reads `berggreen_origins.csv`, `bielefeldt_1900_melodies.csv`,
`haeffner_1820_melodies.csv` and `kingo_graduale_1699_melodies.csv` (column 'Zahn tune for the settings link (2026-12-14)'); `rel_export_v8`
exports the three new sheets; `rel_checks_v6` checks every '… scan page (link, 2026-12-14)' column in all folders, allows the new books as
settings sources only if songbook_links.csv says so, and requires every settings URL to be a scan-page link of its table (now counted in PROBLEMS).
`old/` may be the previous release of the same day: README, SOURCES and the dictionary scripts are idempotent.

Changes in the evening build (DATA v196–v200): two more languages, Lithuanian (LT-, code `lt`) and Greenlandic (KL-, code `kl`), in
`build_site_data.py` (LANG, ID_RE, the list of languages left out of the first-line index) and `assets/app.js` (names, order, filter);
three hymnals named in `HYMNALS` (Heczko's Kancjonał, Bretkūnas 1589, the Greenlandic Tuksiautit 1818). `rel_readme_v4` adds the
Recent-changes line and the LT/KL counts; `rel_dictionary_v8` the new language codes.

2026-12-15 (DATA v202): `rel_readme_v5` (Recent-changes line for the Icelandic Sálmabók 1886); `Sálmabók 1886 (1899 printing)` named in
`HYMNALS` in build_site_data.py.

2026-12-16 (DATA v204): `rel_dictionary_v9` (meanings of the koraali.fi and 'Scan page (link, 2026-12-16)' columns), `rel_readme_v7`
(Recent-changes line), `rel_checks_v7` (scan-page columns of any date, HathiTrust labels '▶ HathiTrust, scan image N' ↔ &seq=N,
koraali.fi labels ↔ /NNN.html). `build_site_data.py`: an appearance row's 'Scan page (link, <date>) URL' becomes the number's "(scan)" link.
2026-12-16 (DATA v215): `rel_readme_v13` (Recent-changes line, Polish round 4).
2026-12-16 (DATA v215): `rel_readme_v14` (Polish rounds 4–5).
2026-12-16 (DATA v215): `rel_export_v9` (+ sheet Koralpsalmboken 1697 melodies), `settings_pages.py` v3 (Koralpsalmboken 1697), `rel_checks_v8` (book name), `rel_dictionary_v13`, `rel_readme_v15`.
2026-12-16 (DATA v215): `rel_readme_v16`.
2026-12-16 (release 1.0 site work, DATA v215): `rel_nordic_sources_v1` (data/core/nordic_tunes.csv, nordic_names_for_zahn_tunes.csv from Nordic_tune_index_v5.xlsx; zahn_sources.csv from Zahn vol. 6 source list, with scan page in vol. 6 = archive.org 1508288358bsb11304504/page/<printed page>, checked on p. 7 = no. 21; adds them to manifest.json; adds koralbogen.dk to SOURCES.md), `build_site_data.py` + `nordic_site.py` (site-data/nordic.json, zsources.json; tunes.json gains [18] Bibl. no., [19] Bibl. link), `rel_dictionary_v14` (meanings of the three files), `rel_readme_v17` (Scope section, originals count, Recent-changes line). Site (assets/app.js): pages #tunes-nordic, #ntune-<ID>, #sources-zahn, #source-<no.>, #open; original marker; About › Scope.
2026-12-16 (tools): `nordic_site.convert` → site-data/convert.json (tune number converter); after `build/viz/viz_data.py` run `python3 build/api_feed.py .` (in repo) → api/ (one JSON per text, tune, Nordic tune, Zahn source; ~33,000 files). Site: #convert, #untranslated, meter-fit badge and search filter, 'Tunes across the family' on text pages, Data page › Data feed.
2026-12-22 (DATA v221): `rel_export_v12` (+ sheets Lindeman 1875, Layriz 1849-55, Eisenach 1854, Tucher 1848), `settings_pages.py` v6 (the four books; ties marked *check* are skipped), `rel_checks_v9` (MDZ labels ↔ ?page= with each book's page offset), `rel_dictionary_v17`, `rel_readme_v20`, `rel_sources_v3`, `rel_settings_pages_v2`; `build_repo.py` takes the version line of the workbook from the README. The run is `2026-12-22_rebuild_r.sh`.
2026-12-22 (DATA v222): `rel_dictionary_v18` (Schrader 1731 columns), `rel_readme_v21`; run `2026-12-22_rebuild_s.sh`; `2026-12-22_rebuild_t.sh` = the same with Zahn texts v19.

2026-12-22 (DATA v224): `rel_export_v14` (+ sheet König 1738 melodies), `settings_pages.py` v7, `rel_checks_v10`, `rel_dictionary_v20`, `rel_sources_v4`, `rel_settings_pages_v3`, `rel_readme_v23`; `build_site_data.py` also reads 'Year (2026-12-09)' for added German texts (flag `yb` = "by" year). The run is `2026-12-22_rebuild_v.sh`.

2026-12-22 (DATA v225, Zahn texts v21): `rel_readme_v24`; otherwise as v224. The run is `2026-12-22_rebuild_w.sh`.

2026-12-22 (site g): spelling search in `assets/app.js` (foldSp, spellKeys, looseMatcher); `build_site_data.py` puts 'Spelling variants' into the flag `var:`; `rel_readme_v25`. The run is `2026-12-22_rebuild_x.sh`.
