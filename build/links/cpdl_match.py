"""Match CPDL page titles (cpdl_titles_*.txt, one per line, from the CPDL API list=allpages, namespace 0,
no redirects) to our first lines. CPDL names a work "Title[, catalogue no.] (Composer)" and a text page by the
text's first line alone. Output: cpdl_hits.json  {text_id: {"works": [[title, composer, catno]], "text": title or ""}}"""
import json, re, sys, collections, unicodedata
titles = [l.rstrip('\n') for l in open(sys.argv[1], encoding='utf-8') if l.strip()]
tx = json.load(open(sys.argv[2]))
def norm(s):
    s = s.lower().replace('ß', 'ss').replace('æ', 'ae').replace('ø', 'o').replace('å', 'a')
    s = unicodedata.normalize('NFKD', s); s = ''.join(c for c in s if not unicodedata.combining(c))
    s = re.sub(r'\[.*?\]|\(.*?\)', ' ', s)
    s = s.replace('th', 't').replace('y', 'i').replace('ck', 'k').replace('ae', 'a').replace('oe', 'o').replace('ue', 'u')
    s = re.sub(r'[^a-z]', '', s)
    return re.sub(r'(.)\1+', r'\1', s)
CAT = re.compile(r',?\s*\b((?:SWV|BWV|BuxWV|TWV|HWV|WoO|Op\.|op\.|K\.|KV|Hob\.|SSWV|LWV|ZWV|GWV|Wq|H\.|BC)\s*[\w./:-]+)\s*$')
works, textpages = collections.defaultdict(list), {}
for t in titles:
    m = re.match(r'^(.*\S)\s*\(([^()]*)\)\s*$', t)
    if m:
        base, comp = m.group(1), m.group(2)
        c = CAT.search(base); cat = c.group(1) if c else ''
        if c: base = base[:c.start()]
        base = re.sub(r'\s*\((?:[^()]*)\)\s*$', '', base)
        k = norm(base)
        if len(k) >= 8: works[k].append([t, comp, cat])
    else:
        k = norm(t)
        if len(k) >= 8: textpages.setdefault(k, t)
import bisect
keys = sorted(set(works) | set(textpages))
cand = {}
for r in tx:
    if r[1] not in ('de', 'da', 'no', 'nn', 'sv', 'en', 'fi', 'cs', 'sk'): continue
    k = norm(r[2])
    if len(k) < 10: continue
    if k in works or k in textpages: cand[r[0]] = (k, 'exact'); continue
    if len(k) < 18 or ' / ' in r[2]: continue
    i = bisect.bisect_left(keys, k)
    longer = [x for x in keys[i:i + 5] if x.startswith(k) and len(x) - len(k) <= 25]
    if len(longer) == 1: cand[r[0]] = (longer[0], 'cpdl longer'); continue
    for j in range(len(k) - 1, 17, -1):
        if k[:j] in works or k[:j] in textpages: cand[r[0]] = (k[:j], 'ours longer'); break
# a CPDL title that is shorter than our line only counts when no other of our texts (same language) starts with it
lang = {r[0]: r[1] for r in tx}
allk = collections.Counter((lang[r[0]], norm(r[2])[:60]) for r in tx)
nk = collections.defaultdict(int)
for r in tx:
    for kk in set(v[0] for v in [cand.get(r[0], ('',))]):
        pass
prefcount = collections.Counter()
ourkeys = [(lang[r[0]], norm(r[2])) for r in tx]
for tid, (k, m) in cand.items():
    if m == 'ours longer':
        prefcount[tid] = sum(1 for lg, ok in ourkeys if lg == lang[tid] and ok.startswith(k))
out, why = {}, collections.Counter()
for tid, (k, m) in cand.items():
    if m == 'ours longer' and prefcount[tid] > 1: why['shared opening'] += 1; continue
    out[tid] = {'works': works.get(k, []), 'text': textpages.get(k, ''), 'match': m}
    why[m] += 1
print(dict(why))
json.dump(out, open('cpdl_hits.json', 'w'), ensure_ascii=False)
c = collections.Counter(r[0][:2] for r in out)
print(len(out), 'texts;', dict(c), '; with text page', sum(1 for v in out.values() if v['text']), '; settings', sum(len(v['works']) for v in out.values()))
