"""rel_tune_source_pages_v3.py (2026-12-17; v2 + Ebeling 1667 by part)
Writes data/core/zahn_tune_source_pages.csv: for each Zahn tune whose first source has a digitized copy laid out page by page,
the scan of the very page (or leaf) Zahn cites. Adds the table to manifest.json.
Books covered so far (BOOKS below):
  110 Waldis 1553, Staatsbibliothek zu Berlin PPN893155489. Zahn cites leaves ('Bl. 36', 'Bl. 108b'). Scan = 20 + 2*leaf - 1 (recto)
      or 20 + 2*leaf (verso). Checked against the printed leaf numbers on scans 91 (Bl. 36) and 499 (Bl. 240), 2026-12-17.
      Zahn's few 'S. N' citations are read as leaves too and marked check.
  MDZ books (v2): page lists taken from the library's IIIF manifests and saved in sources/mdz_page_labels_2026-12-17.json
      (source no. -> MDZ id and the printed page label of every scan). Zahn's 'S. N' (or 'Seite N') is looked up among the labels;
      where the number occurs more than once, the scan in the book's main page run is taken; a page missing from the labels
      falls back to the nearest page before it, marked check. 'Nr.' citations are not resolved (that needs the book's contents).
  706 Ebeling, Pauli Gerhardi Geistliche Andachten, Berlin 1666/67 (v3): ten parts of twelve songs at MDZ, bsb00083163 (part 1)
      to bsb00083172 (part 10). Zahn's 'Nr. N' links to part ceil(N/12); checked with Nr. 14 (Zahn 6951), found in part 2.
Usage: python3 rel_tune_source_pages_v3.py <release dir> [mdz_page_labels.json]"""
import sys, os, re, csv, json
REL = sys.argv[1]; CORE = os.path.join(REL, 'data', 'core')
def waldis(cit):
    m = re.search(r'\b(Bl|S)\.\s*(\d+)\s*(b?)\b', cit)
    if not m: return None
    leaf, verso = int(m.group(2)), bool(m.group(3))
    if not 1 <= leaf <= 271: return None
    scan = 20 + 2 * leaf - (0 if verso else 1)
    url = f'https://digital.staatsbibliothek-berlin.de/werkansicht?PPN=PPN893155489&PHYSID=PHYS_{scan:04d}'
    how = 'leaf number read from Zahn; scan worked out from the library\'s leaf count (checked at leaves 36 and 240)'
    if m.group(1) == 'S': how += '; Zahn writes S. (page), read here as a leaf: check'
    return url, f"{leaf}{'v' if verso else 'r'}", how
BOOKS = {'110': waldis}
def ebeling(cit):
    m = re.search(r'Nr\.\s*(\d+)', cit)
    if not m: return None
    n = int(m.group(1))
    if not 1 <= n <= 120: return None
    k = (n - 1) // 12 + 1
    return (f'https://www.digitale-sammlungen.de/view/bsb{83162 + k:08d}', f'part {k}, no. {n}',
            'song number read from Zahn; part worked out at twelve songs to a part (checked with no. 14)')
BOOKS['706'] = ebeling
def mdz_book(bid, labels):
    nums = [int(l) if l.isdigit() else None for l in labels]
    # runs: consecutive stretches where page numbers rise; the main run is the one covering most pages
    runs, cur, last = [], [], None
    for i, n in enumerate(nums):
        if n is None: continue
        if last is not None and n < last: runs.append(cur); cur = []
        cur.append(i); last = n
    if cur: runs.append(cur)
    main = set(max(runs, key=len)) if runs else set()
    def f(cit):
        m = re.search(r'\b(?:S\.|Seite)\s*(\d+)\b', cit)
        if not m: return None
        p = int(m.group(1)); hits = [i for i, n in enumerate(nums) if n == p]
        how = "printed page read from Zahn; scan found by its page label in the library's IIIF manifest"
        inmain = [i for i in hits if i in main]
        if inmain: i = inmain[0]
        elif hits: i = hits[0]; how += '; page found outside the main page run: check'
        else:
            before = [i for i in main if nums[i] < p]
            if not before: return None
            i = max(before, key=lambda k: nums[k]); how += f'; page {p} has no label of its own, nearest page before it linked: check'
        return f'https://www.digitale-sammlungen.de/view/{bid}?page={i + 1}', f'p. {p}', how
    return f
MDZ = sys.argv[2] if len(sys.argv) > 2 else ''
if MDZ:
    for src, v in json.load(open(MDZ, encoding='utf-8')).items():
        BOOKS[src] = mdz_book(v['id'], v['labels'])
rows = []
with open(os.path.join(CORE, 'zahn_tunes.csv'), encoding='utf-8') as f:
    for r in csv.DictReader(f):
        b = r['Bibl. no.']
        if b in BOOKS and not r['Duplicate of row'].strip():
            got = BOOKS[b](r['Standard citation'])
            if got:
                rows.append({'Zahn no.': r['Zahn no.'], 'Zahn source no.': b, 'Cited by Zahn': r['Standard citation'],
                             'Scan of the page (link)': got[0], 'Leaf / page': got[1], 'How the page was found': got[2]})
F = ['Zahn no.', 'Zahn source no.', 'Cited by Zahn', 'Scan of the page (link)', 'Leaf / page', 'How the page was found']
with open(os.path.join(CORE, 'zahn_tune_source_pages.csv'), 'w', encoding='utf-8', newline='') as f:
    w = csv.DictWriter(f, fieldnames=F); w.writeheader(); w.writerows(rows)
MP = os.path.join(REL, 'manifest.json'); M = json.load(open(MP, encoding='utf-8'))
L = M['files'] if isinstance(M, dict) else M
L[:] = [x for x in L if x.get('file') != 'data/core/zahn_tune_source_pages.csv']
L.append(dict(file='data/core/zahn_tune_source_pages.csv', sheet='(CSV)', source_file='zahn_tunes.csv + digitized copies (2026-12-17)' + (' + ' + os.path.basename(MDZ) if MDZ else ''), rows=len(rows), columns=len(F)))
json.dump(M, open(MP, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('tune source pages', len(rows))
