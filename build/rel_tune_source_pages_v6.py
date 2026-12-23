"""rel_tune_source_pages_v6.py (2026-12-22; v5 + the page finds in sources/tune_page_finds_2026-12-22.csv: books at the Bavarian State
Library linked on 2026-12-22, by printed page, and hymn numbers located by text search; 4th argument)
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
  163 Bohemian Brethren, Kirchengeseng 1566 (v4): UB Paderborn copy, leaf list (leaf -> scan id) read from the library's METS on
      2026-12-17 and saved as sources/paderborn_1816224_leaves_2026-12-17.txt (575 leaves checked against the library's list).
      Zahn's 'Bl. N' (recto) / 'Bl. Nb' (verso) and 'III. Bl. VI' (third part, Roman leaves). Where the library's labels repeat
      a leaf (67v) or the binding has leaves out of order (135-138), the link is marked check.
  380 Praetorius, Musae Sioniae (v5): the part (V-IX, II) is read from Zahn's own citation ('First source (as cited by Zahn)'),
      not from the standard citation, which gives 'VI. 1609' for every row. Parts V-IX link to the Herzog August Bibliothek
      Wolfenbuettel part-books (2.5 Musica (5)-(9)), part II to IMSLP. Links go to the part; Zahn's 'Nr.' is shown but not yet
      located inside the part-books.
Usage: python3 rel_tune_source_pages_v5.py <release dir> [mdz_page_labels.json] [paderborn_leaves.txt]"""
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
MS = {'V': 5, 'VI': 6, 'VII': 7, 'VIII': 8, 'IX': 9}
def musae(cit):
    p = re.findall(r'\b(IX|VIII|VII|VI|IV|V|III|II|I)\b', cit)
    if len(p) != 1: return None
    nr = re.search(r'Nr\.?\s*(\d+)', cit); lab = f'part {p[0]}' + (f', no. {nr.group(1)}' if nr else '')
    how = "part read from Zahn's own citation; link goes to that part (voice part-books), the number is not yet located in it"
    if p[0] in MS: return f'https://diglib.hab.de/drucke/2-5-musica-{MS[p[0]]}s/start.htm', lab, how
    if p[0] == 'II': return 'https://imslp.org/wiki/Musae_Sioniae%2C_Theil_2_(Praetorius%2C_Michael)', lab, how
    return None
RAW = {'380': musae}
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
PB = sys.argv[3] if len(sys.argv) > 3 else ''
if PB:
    main, third, seen = {}, {}, set(); dup = set()
    lines = open(PB, encoding='utf-8').read().strip().split('\n')
    for x in lines[0].split(','):
        lab, i = x.split(':'); (dup.add(lab) if lab in main else main.setdefault(lab, i))
    for x in lines[1].split(','):
        _, lab, i = x.split(':'); third[lab.strip('[]')] = i
    def bbr(cit):
        m = re.search(r'III[.,]\s*Bl\.\s*([IVXL]+)\s*(b?)', cit)
        if m:
            lab = m.group(1) + ('v' if m.group(2) else 'r'); i = third.get(lab)
            if not i: return None
            return f'https://digital.ub.uni-paderborn.de/eab/content/pageview/{i}', 'part III, leaf ' + lab, 'leaf read from Zahn; scan found by its leaf label in the library\'s METS'
        m = re.search(r'Bl\.\s*(\d+)\s*(b?)', cit)
        if not m: return None
        lab = m.group(1) + ('v' if m.group(2) else 'r'); i = main.get(lab)
        if not i: return None
        how = "leaf read from Zahn; scan found by its leaf label in the library's METS"
        if lab in dup or m.group(1) in ('135', '136', '137', '138'): how += '; leaf labels repeat or are out of order here: check'
        return f'https://digital.ub.uni-paderborn.de/eab/content/pageview/{i}', 'leaf ' + lab, how
    BOOKS['163'] = bbr
if MDZ:
    for src, v in json.load(open(MDZ, encoding='utf-8')).items():
        BOOKS[src] = mdz_book(v['id'], v['labels'])
rows = []
with open(os.path.join(CORE, 'zahn_tunes.csv'), encoding='utf-8') as f:
    for r in csv.DictReader(f):
        b = r['Bibl. no.']
        if (b in BOOKS or b in RAW) and not r['Duplicate of row'].strip():
            cit = r['First source (as cited by Zahn)'] if b in RAW else r['Standard citation']
            got = (RAW.get(b) or BOOKS[b])(cit)
            if got:
                rows.append({'Zahn no.': r['Zahn no.'], 'Zahn source no.': b, 'Cited by Zahn': cit,
                             'Scan of the page (link)': got[0], 'Leaf / page': got[1], 'How the page was found': got[2]})
FINDS = sys.argv[4] if len(sys.argv) > 4 else ''
if FINDS:
    got = {r['Zahn no.'] for r in rows}
    with open(FINDS, encoding='utf-8') as f: rows += [r for r in csv.DictReader(f) if r['Zahn no.'] not in got]
F = ['Zahn no.', 'Zahn source no.', 'Cited by Zahn', 'Scan of the page (link)', 'Leaf / page', 'How the page was found']
with open(os.path.join(CORE, 'zahn_tune_source_pages.csv'), 'w', encoding='utf-8', newline='') as f:
    w = csv.DictWriter(f, fieldnames=F); w.writeheader(); w.writerows(rows)
MP = os.path.join(REL, 'manifest.json'); M = json.load(open(MP, encoding='utf-8'))
L = M['files'] if isinstance(M, dict) else M
L[:] = [x for x in L if x.get('file') != 'data/core/zahn_tune_source_pages.csv']
L.append(dict(file='data/core/zahn_tune_source_pages.csv', sheet='(CSV)', source_file='zahn_tunes.csv + digitized copies (2026-12-17)' + (' + ' + os.path.basename(MDZ) if MDZ else ''), rows=len(rows), columns=len(F)))
json.dump(M, open(MP, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('tune source pages', len(rows))
