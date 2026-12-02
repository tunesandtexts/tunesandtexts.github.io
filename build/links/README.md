# links/ — inputs for outside links (read by build/outlinks.py)

Gathered 2026-12-01 in a browser from query.wikidata.org and bach-chorales.com (the build machine cannot reach them).

- `people_wikidata_2026-12-01.tsv` — the 320 authority persons whose GND ID is on a Wikidata item (matched by GND, P227), with Wikipedia page titles (en/de/da/no/sv) and the item's IMSLP (P839), CPDL (P2000), hymnary.org person (P6300), Deutsche Biographie (P7902) and Bach digital person (P14191) IDs.
- `wd_hymns.tsv` — 3,121 Wikidata items of the classes chorale / Christian hymn / hymn with a German, Danish, Norwegian, Swedish or English label, their Wikipedia links, CPDL, IMSLP and hymnary text IDs. `wd_htext.tsv` / `wd_htune.tsv` — items with a hymnary.org text (P6348) or tune (P6431) ID and a Wikipedia, CPDL or IMSLP link.
- `text_wd_hits.json` — our first lines matched to `wd_hymns.tsv` labels after spelling normalisation (exact, or one is the start of the other with at least four words each).
- `hymn_links.py` → `text_links_2026-12-01.tsv` — the matches kept: exact matches; start-of-line matches only where the Wikidata label is the longer one or only one of our texts matches; not stanza variants ("…/ …" first lines) or items labelled as a BWV setting. 221 texts.
- `bwv_zahn.json` (536 rows) — J. S. Bach's chorale settings with their Zahn numbers. `bach_chorale_table_2026-12-01.tsv` — the bach-chorales.com "Sortable Index of the Chorales by J.S. Bach" (after NBA III/2.1–2.2) downloaded 2026-12-01 to check it: 399 of the BWV numbers in both agree on the Zahn number, the one difference (BWV 361: 4797, 4798d) is a refinement, the rest differ only in how the BWV number is written.

- `cpdl_titles_2026-12-01.txt` — every CPDL main-namespace page title (70,087, no redirects), from the CPDL API through the owner's Chrome (CPDL's bot check blocks the built-in browser). `cpdl_match.py` → `cpdl_hits.json`: 762 texts with a CPDL text page (149; checked against CPDL's Category:Text pages) or settings (1,911; "Title[, catalogue no.] (Composer)"). Same rules as for Wikidata: a CPDL title shorter than our line counts only when no other of our texts begins with it; stanza variants left out.
- Tune pages also link to a CPDL and an IMSLP search.
