"""Pick reliable text -> Wikidata matches and collect their outside links (Wikipedia, CPDL, IMSLP).
Inputs: text_wd_hits.json (label matches), wd_hymns.tsv, wd_htext.tsv (Wikidata items with a Hymnary text ID),
en_texts.csv (our hymnary URLs). Output: text_links_2026-12-01.tsv"""
import json, csv, re, sys, collections, os
H = os.path.dirname(os.path.abspath(__file__))
CORE = sys.argv[1]
tx = {t[0]: t for t in json.load(open(sys.argv[2]))}
hits = json.load(open(os.path.join(H, 'text_wd_hits.json')))
def rows(f): return list(csv.DictReader(open(os.path.join(H, f), encoding='utf-8'), delimiter='\t'))
items = {r['item']: r for r in rows('wd_hymns.tsv')}
for r in rows('wd_htext.tsv'):
    items.setdefault(r['item'], r)
def norm(s): return re.sub(r'[^a-z]', '', s.lower())
pref = collections.Counter(v[0] for v in hits.values() if v[1] != 'exact')
out, why = {}, collections.Counter()
for tid, (q, mode, label) in hits.items():
    if re.search(r'BWV|Erstellen', label): why['bad label'] += 1; continue
    if mode != 'exact':
        ours = tx[tid][2]
        if len(norm(ours)) >= len(norm(label)) and pref[q] > 1: why['ambiguous prefix'] += 1; continue
        if ' / ' in ours: why['stanza variant'] += 1; continue
    out[tid] = (q, 'label ' + mode)
# Hymnary text IDs
ht2q = {r['ht']: r['item'] for r in items.values() if r.get('ht')}
n = 0
for r in csv.DictReader(open(os.path.join(CORE, 'en_texts.csv'), encoding='utf-8-sig')):
    m = re.search(r'/text/([^/?#]+)', r.get('hymnary URL', ''))
    if m and m.group(1) in ht2q:
        q = ht2q[m.group(1)]
        if r['EN ID'] in out and out[r['EN ID']][0] != q: why['hymnary differs from label'] += 1
        out[r['EN ID']] = (q, 'hymnary text ID'); n += 1
print('hymnary-ID matches', n, dict(why))
cols = ['enw', 'dew', 'daw', 'now', 'svw', 'cp', 'im']
with open(os.path.join(H, 'text_links_2026-12-01.tsv'), 'w', encoding='utf-8') as f:
    f.write('text_id\tqid\tbasis\t' + '\t'.join(cols) + '\n')
    for tid in sorted(out):
        q, b = out[tid]; it = items.get(q, {})
        f.write('\t'.join([tid, q, b] + [it.get(c, '') or '' for c in cols]) + '\n')
c = collections.Counter()
for tid, (q, b) in out.items():
    for col in cols:
        if items.get(q, {}).get(col): c[col] += 1
print(len(out), 'texts linked;', dict(c))
