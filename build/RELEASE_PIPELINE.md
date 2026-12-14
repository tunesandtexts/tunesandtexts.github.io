# Release and site build (as run 2026-12-14 afternoon, DATA v195)

From a working folder holding the DATA, Master and Zahn-texts workbooks, the previous release folder (`old/`) and this repo (`repo/`):

```
python3 repo/build/rel_export_v8.py rel DATA.xlsx Master_File_linked_v17.xlsx Zahn_texts_and_links_v18.xlsx
python3 <scripts>/2026-11-20_release_0.9_finish_v4.py rel Master_File_linked_v17.xlsx
cp old/README.md old/SOURCES.md old/SOURCE_AUDIT.csv rel/
python3 repo/build/rel_dictionary_v7.py rel old/DATA_DICTIONARY.md
python3 repo/build/rel_postpatch_v2.py rel 18 2026-12-14
python3 repo/build/rel_readme_v3.py rel 195 17 18 2026-12-14
python3 repo/build/rel_sources_v2.py rel
(cd repo && python3 build/build_site_data.py ../rel site-data)      # + settings_pages.py (tune pages → chorale-book pages)
python3 repo/build/rel_extras_v3.py rel repo/site-data
python3 repo/build/rel_settings_pages_v1.py rel repo/site-data
python3 repo/build/rel_readme_v3.py rel 195 17 18 2026-12-14
python3 repo/build/rel_checks_v6.py rel                              # must end PROBLEMS 0
zip the release folder
(cd repo && python3 build/build_repo.py ../rel . && python3 build/viz/viz_data.py)
```

Changes on 2026-12-14: Icelandic (IS-) and Faroese (FO-) texts are now languages of their own on the site; the authority list also matches the
full-name credit forms that DATA v186–v190 brought in (`authority.py`); tune pages list pages of public-domain chorale books
(`settings_pages.py`, `tunelinks.json` key `pg`, shown in the "Settings and outside links" box).

Changes in the afternoon build (DATA v195): `settings_pages.py` v2 also reads `berggreen_origins.csv`, `bielefeldt_1900_melodies.csv`,
`haeffner_1820_melodies.csv` and `kingo_graduale_1699_melodies.csv` (column 'Zahn tune for the settings link (2026-12-14)'); `rel_export_v8`
exports the three new sheets; `rel_checks_v6` checks every '… scan page (link, 2026-12-14)' column in all folders, allows the new books as
settings sources only if songbook_links.csv says so, and requires every settings URL to be a scan-page link of its table (now counted in PROBLEMS).
`old/` may be the previous release of the same day: README, SOURCES and the dictionary scripts are idempotent.
