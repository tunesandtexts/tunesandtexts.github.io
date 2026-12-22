"""2026-12-16 (release 1.0 work): three tables into data/core/ of a release folder.
  nordic_tunes.csv                 the Nordic tune index (Nordic_tune_index_v5.xlsx, sheet Tunes): melodies of the Nordic traditions that are
                                   not Zahn melodies, with permanent IDs DK-T / NO-T / SV-T / FI-T.
  nordic_names_for_zahn_tunes.csv  the names under which Zahn melodies appear in Nordic tune books (same workbook).
  zahn_sources.csv                 Zahn's list of printed and manuscript sources (vol. 6, 1893), as extracted 2026-10-31
                                   (zahn_vol6_sources_linked.csv), with the scan page in vol. 6 on archive.org.
  zahn_source_scans.csv            (v2, 2026-12-16) digitized copies of Zahn's sources found online, one row per link, with how well
                                   the copy matches Zahn's entry (same edition / probable / another edition / check).
Usage: python3 rel_nordic_sources_v2.py <release dir> <Nordic_tune_index_v5.xlsx> <zahn_vol6_sources_linked.csv> [zahn_source_scans.csv]"""
import sys, os, csv, pandas as pd
REL, IDX, SRC = sys.argv[1:4]
SCANS = sys.argv[4] if len(sys.argv) > 4 else ''
CORE = os.path.join(REL, 'data', 'core')
x = pd.read_excel(IDX, sheet_name=None, dtype=str)
t = x['Tunes'].fillna('').drop(columns=['Name key'], errors='ignore')
t = t.rename(columns={'Zahn': 'Compared with Zahn'})
t.to_csv(os.path.join(CORE, 'nordic_tunes.csv'), index=False, encoding='utf-8')
n = x['Nordic names for Zahn tunes'].fillna('')
n.to_csv(os.path.join(CORE, 'nordic_names_for_zahn_tunes.csv'), index=False, encoding='utf-8')
s = pd.read_csv(SRC, dtype=str).fillna('')
V6 = 'https://archive.org/details/1508288358bsb11304504/page/{}/mode/1up'
s['Scan page in Zahn vol. 6'] = s['Page'].map(lambda p: '▶ Zahn VI, p. %s' % p if p.isdigit() else '')
s['Scan page in Zahn vol. 6 URL'] = s['Page'].map(lambda p: V6.format(p) if p.isdigit() else '')
s.to_csv(os.path.join(CORE, 'zahn_sources.csv'), index=False, encoding='utf-8')
import json
sc = pd.read_csv(SCANS, dtype=str).fillna('') if SCANS else None
if sc is not None:
    bad = set(sc['Zahn source no.']) - set(s['Zahn source no.']); assert not bad, bad
    sc.to_csv(os.path.join(CORE, 'zahn_source_scans.csv'), index=False, encoding='utf-8')
M = json.load(open(os.path.join(REL, 'manifest.json')))
M = [m for m in M if m['file'] not in ('data/core/nordic_tunes.csv', 'data/core/nordic_names_for_zahn_tunes.csv', 'data/core/zahn_sources.csv', 'data/core/zahn_source_scans.csv')]
M += [dict(file='data/core/nordic_tunes.csv', sheet='Tunes', source_file=os.path.basename(IDX), rows=len(t), columns=len(t.columns)),
      dict(file='data/core/nordic_names_for_zahn_tunes.csv', sheet='Nordic names for Zahn tunes', source_file=os.path.basename(IDX), rows=len(n), columns=len(n.columns)),
      dict(file='data/core/zahn_sources.csv', sheet='(CSV)', source_file='zahn_vol6_sources_linked.csv (Zahn vol. 6 source list, extracted 2026-10-31)', rows=len(s), columns=len(s.columns))]
if sc is not None:
    M += [dict(file='data/core/zahn_source_scans.csv', sheet='(CSV)', source_file=os.path.basename(SCANS) + ' (searched online 2026-12-16)', rows=len(sc), columns=len(sc.columns))]
json.dump(M, open(os.path.join(REL, 'manifest.json'), 'w'), indent=1, ensure_ascii=False)
# SOURCES.md: the melody list of koralbogen.dk, used for the Nordic tune index, was not yet listed (2026-12-16)
SP = os.path.join(REL, 'SOURCES.md')
if os.path.exists(SP):
    src = open(SP, encoding='utf-8').read()
    if 'koralbogen.dk' not in src:
        line = ("- **koralbogen.dk (Den Danske Koralbog online), melody list** (website, read 2026-12-09). Took: melody titles and composer "
                "credits, list only (no notes; nothing behind the login), for the Nordic tune index (`data/core/nordic_tunes.csv`). "
                "Terms: the site's own; titles and credits are taken as facts, nothing is copied. Credit: koralbogen.dk, Den Danske Koralbog.\n")
        lines = src.split('\n'); k = max(i for i, l in enumerate(lines) if l.startswith('- **')) + 1
        lines.insert(k, line.rstrip('\n')); open(SP, 'w', encoding='utf-8').write('\n'.join(lines))
if sc is not None and os.path.exists(SP):
    src = open(SP, encoding='utf-8').read()
    if 'Digitized copies of Zahn' not in src:
        line = ("- **Digitized copies of Zahn's sources** (library viewers and catalogues: MDZ / Bayerische Staatsbibliothek, Deutsche Digitale Bibliothek, "
                "SLUB Dresden, Stadtbibliothek Nürnberg, SuUB Bremen, Atla Digital Library, University of Pittsburgh; IMSLP; searched 2026-12-16). "
                "Took: links only, with year and edition of each copy, for `data/core/zahn_source_scans.csv`. Nothing is copied from the scans. "
                "Credit: the holding libraries named in the table.")
        lines = src.split('\n'); k = max(i for i, l in enumerate(lines) if l.startswith('- **')) + 1
        lines.insert(k, line); open(SP, 'w', encoding='utf-8').write('\n'.join(lines))
print('nordic_tunes', len(t), '| nordic_names_for_zahn_tunes', len(n), '| zahn_sources', len(s), '| scans', 0 if sc is None else len(sc))
