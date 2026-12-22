"""rel_tune_source_pages_v1.py (2026-12-17)
Writes data/core/zahn_tune_source_pages.csv: for each Zahn tune whose first source has a digitized copy laid out page by page,
the scan of the very page (or leaf) Zahn cites. Adds the table to manifest.json.
Books covered so far (BOOKS below):
  110 Waldis 1553, Staatsbibliothek zu Berlin PPN893155489. Zahn cites leaves ('Bl. 36', 'Bl. 108b'). Scan = 20 + 2*leaf - 1 (recto)
      or 20 + 2*leaf (verso). Checked against the printed leaf numbers on scans 91 (Bl. 36) and 499 (Bl. 240), 2026-12-17.
      Zahn's few 'S. N' citations are read as leaves too and marked check.
Usage: python3 rel_tune_source_pages_v1.py <release dir>"""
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
L.append(dict(file='data/core/zahn_tune_source_pages.csv', sheet='(CSV)', source_file='zahn_tunes.csv + digitized copies (2026-12-17)', rows=len(rows), columns=len(F)))
json.dump(M, open(MP, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('tune source pages', len(rows))
