"""Build site-data/viz.json for the charts (assets/charts.js).

Inputs: data/core/zahn_tunes.csv, site-data/appear.json, site-data/hymnals.json,
build/viz/zahn_sources_places.tsv (Zahn vol. VI source list: no., year, short form, place),
build/viz/place_coords.tsv (approximate coordinates by Claude, 2026-12-12).

Output (compact):
  places: [[place, lat, lon], ...]
  map:    [[place index, year, zahn no.], ...]   one row per tune with a placed, dated first source
  life:   {zahn no.: [[decade, zahn citations, indexed hymnals], ...]}
  unplaced: count of dated tunes whose first source has no usable place
Run from the repo root: python3 build/viz/viz_data.py
"""
import csv, json, re, collections, os

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
P = lambda *a: os.path.join(ROOT, *a)

def rd_tsv(p):
    with open(p, encoding='utf-8') as f:
        return list(csv.DictReader(f, delimiter='\t'))

coords = {r['place']: (float(r['lat']), float(r['lon'])) for r in rd_tsv(P('build/viz/place_coords.tsv'))}
src_place = {}
for r in rd_tsv(P('build/viz/zahn_sources_places.tsv')):
    pl = re.split(r'[(;,/]', r.get('Place') or '')[0].strip().rstrip('?').strip()
    if pl:
        src_place[r['Zahn source no.']] = pl

with open(P('data/core/zahn_tunes.csv'), encoding='utf-8') as f:
    tunes = list(csv.DictReader(f))

YEAR = re.compile(r'\b(1[45678]\d\d)\b')
def year(s):
    m = YEAR.search(s or '')
    return int(m.group(1)) if m else None

places, pidx, maprows, life, seen = [], {}, [], {}, set()
unplaced = 0
for r in tunes:
    no = r['Zahn no.']
    if no in seen:
        continue
    seen.add(no)
    y = year(r.get('Source year (corrected)') or '') or year(r.get('Source year') or '')
    # map: first source place
    pl = src_place.get((r.get('Bibl. no.') or '').strip())
    if y:
        if pl in coords:
            if pl not in pidx:
                pidx[pl] = len(places)
                places.append([pl, coords[pl][0], coords[pl][1]])
            maprows.append([pidx[pl], y, no])
        else:
            unplaced += 1
    # life: Zahn's first source + every dated later source he cites
    yrs = ([y] if y else []) + [int(x) for x in YEAR.findall(r.get('Later sources') or '')]
    if yrs:
        life[no] = collections.Counter((v // 10) * 10 for v in yrs)

# indexed hymnals (appearances), one count per hymnal and tune
hy = {h['code']: int(h['year']) for h in json.load(open(P('site-data/hymnals.json'), encoding='utf-8')) if str(h.get('year') or '').isdigit()}
hcount = collections.defaultdict(collections.Counter)
pairs = set()
for a in json.load(open(P('site-data/appear.json'), encoding='utf-8')):
    if a[1] not in hy or not a[4]:
        continue
    for no in a[4].split():
        if (no, a[1]) in pairs:
            continue
        pairs.add((no, a[1]))
        hcount[no][(hy[a[1]] // 10) * 10] += 1

out_life = {}
for no in set(life) | set(hcount):
    z, h = life.get(no, {}), hcount.get(no, {})
    out_life[no] = [[d, z.get(d, 0), h.get(d, 0)] for d in sorted(set(z) | set(h))]

json.dump({'places': places, 'map': maprows, 'life': out_life, 'unplaced': unplaced,
           'note': 'Places from Zahn vol. VI source list; coordinates approximate (Claude, 2026-12-12).'},
          open(P('site-data/viz.json'), 'w', encoding='utf-8'), ensure_ascii=False, separators=(',', ':'))
print('places', len(places), 'map rows', len(maprows), 'unplaced', unplaced, 'life', len(out_life))
