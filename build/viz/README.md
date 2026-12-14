# Charts data (2026-12-12)

- `viz_data.py` → `site-data/viz.json`: the map of first printings and each tune's "life in print". Run from the repo root after `build_site_data.py` (it reads `site-data/appear.json` and `hymnals.json`).
- `zahn_sources_places.tsv`: Zahn's source list (vol. VI; no., year, short form, place), copied from the project's `zahn_vol6_sources_linked.csv`.
- `place_coords.tsv`: approximate coordinates for 191 places, written by Claude from general knowledge (2026-12-12; not checked against a gazetteer). Regions (Schlesien, Franken …), uncertain places ("Elbing? Danzig?") and places outside Europe (Allentown, New York) are left without coordinates.
- `europe_cut.js`: how `assets/vendor/europe.json` was cut.

Everything else on the Charts page and the hymn-page timeline is counted in the browser (`assets/charts.js`) from the site data already loaded.
