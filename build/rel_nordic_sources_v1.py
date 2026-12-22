"""2026-12-16 (release 1.0 work): three tables into data/core/ of a release folder.
  nordic_tunes.csv                 the Nordic tune index (Nordic_tune_index_v5.xlsx, sheet Tunes): melodies of the Nordic traditions that are
                                   not Zahn melodies, with permanent IDs DK-T / NO-T / SV-T / FI-T.
  nordic_names_for_zahn_tunes.csv  the names under which Zahn melodies appear in Nordic tune books (same workbook).
  zahn_sources.csv                 Zahn's list of printed and manuscript sources (vol. 6, 1893), as extracted 2026-10-31
                                   (zahn_vol6_sources_linked.csv), with the scan page in vol. 6 on archive.org.
Usage: python3 rel_nordic_sources_v1.py <release dir> <Nordic_tune_index_v5.xlsx> <zahn_vol6_sources_linked.csv>"""
import sys, os, csv, pandas as pd
REL, IDX, SRC = sys.argv[1:4]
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
M = json.load(open(os.path.join(REL, 'manifest.json')))
M = [m for m in M if m['file'] not in ('data/core/nordic_tunes.csv', 'data/core/nordic_names_for_zahn_tunes.csv', 'data/core/zahn_sources.csv')]
M += [dict(file='data/core/nordic_tunes.csv', sheet='Tunes', source_file=os.path.basename(IDX), rows=len(t), columns=len(t.columns)),
      dict(file='data/core/nordic_names_for_zahn_tunes.csv', sheet='Nordic names for Zahn tunes', source_file=os.path.basename(IDX), rows=len(n), columns=len(n.columns)),
      dict(file='data/core/zahn_sources.csv', sheet='(CSV)', source_file='zahn_vol6_sources_linked.csv (Zahn vol. 6 source list, extracted 2026-10-31)', rows=len(s), columns=len(s.columns))]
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
print('nordic_tunes', len(t), '| nordic_names_for_zahn_tunes', len(n), '| zahn_sources', len(s))
