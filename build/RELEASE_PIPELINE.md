# Release and site build (as run 2026-12-14, DATA v194)

From a working folder holding the DATA, Master and Zahn-texts workbooks, the previous release folder (`old/`) and this repo (`repo/`):

```
python3 repo/build/rel_export_v7.py rel DATA.xlsx Master_File_linked_v17.xlsx Zahn_texts_and_links_v18.xlsx
python3 <scripts>/2026-11-20_release_0.9_finish_v4.py rel Master_File_linked_v17.xlsx
cp old/README.md old/SOURCES.md old/SOURCE_AUDIT.csv rel/
python3 repo/build/rel_dictionary_v6.py rel old/DATA_DICTIONARY.md
python3 repo/build/rel_postpatch_v2.py rel 18 2026-12-14
python3 repo/build/rel_readme_v2.py rel 194 17 18 2026-12-14
python3 repo/build/rel_sources_v1.py rel
(cd repo && python3 build/build_site_data.py ../rel site-data)      # + settings_pages.py (tune pages → chorale-book pages)
python3 repo/build/rel_extras_v3.py rel repo/site-data
python3 repo/build/rel_settings_pages_v1.py rel repo/site-data
python3 repo/build/rel_readme_v2.py rel 194 17 18 2026-12-14
python3 repo/build/rel_checks_v5.py rel                              # must end PROBLEMS 0
zip the release folder
(cd repo && python3 build/build_repo.py ../rel . && python3 build/viz/viz_data.py)
```

Changes on 2026-12-14: Icelandic (IS-) and Faroese (FO-) texts are now languages of their own on the site; the authority list also matches the
full-name credit forms that DATA v186–v190 brought in (`authority.py`); tune pages list pages of public-domain chorale books
(`settings_pages.py`, `tunelinks.json` key `pg`, shown in the "Settings and outside links" box).
