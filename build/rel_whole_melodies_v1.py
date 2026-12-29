"""2026-12-29: Zahn's whole melodies, read by program from the scanned pages (scripts/2026-12-29_whole_melodies_reader). Only the tunes marked "no doubts" are taken.
Usage: python3 rel_whole_melodies_v1.py data <release dir> <melodies.csv>            writes data/core/zahn_whole_melodies.csv + manifest (before the dictionary)
       python3 rel_whole_melodies_v1.py site <release dir> <repo dir> <line ends.json>   writes site-data/melodies/<n>.json, a hundred Zahn numbers to a file: {no: [notes, lengths, notes before each line end]}"""
import sys, csv, json, os, re, collections
MODE, REL = sys.argv[1:3]; CSVF = os.path.join(REL, 'data', 'core', 'zahn_whole_melodies.csv')
F = ['Zahn no.', 'Notes (whole melody)', 'Note lengths (whole melody)', 'How the melody was read']
OUT = set()   # tunes to be left out by hand (v290: none; the eight of v289 were looked at)
if MODE == 'data':
    rows = [[r['Zahn no.'], r['Notes'], r['Lengths'], 'by program, not checked note by note; the opening and the final note are checked' + ('; its doubtful places were looked at on the page' if 'looked at on the page' in r['Remarks'] else '')] for r in csv.DictReader(open(sys.argv[3], encoding='utf-8-sig')) if r['Reading'] == 'no doubts' and r['Zahn no.'] not in OUT]
    w = csv.writer(open(CSVF, 'w', encoding='utf-8', newline='')); w.writerow(F); w.writerows(rows)
    MP = os.path.join(REL, 'manifest.json'); M = json.load(open(MP, encoding='utf-8')); L = M['files'] if isinstance(M, dict) else M
    L[:] = [x for x in L if x.get('file') != 'data/core/zahn_whole_melodies.csv']
    L.append(dict(file='data/core/zahn_whole_melodies.csv', sheet='(CSV)', source_file=os.path.basename(sys.argv[3]), rows=len(rows), columns=len(F)))
    json.dump(M, open(MP, 'w', encoding='utf-8'), ensure_ascii=False, indent=1); print('whole melodies', len(rows))
else:
    BR = json.load(open(sys.argv[4])); D = collections.defaultdict(dict); T = {r['Zahn no.']: r for r in csv.DictReader(open(os.path.join(REL, 'data', 'core', 'zahn_tunes.csv'), encoding='utf-8-sig')) if not r['Duplicate of row'].strip()}; bad = 0
    for r in csv.DictReader(open(CSVF, encoding='utf-8')):
        z, n, l = r['Zahn no.'], r[F[1]], r[F[2]]; t = T[z]
        # must still agree with the checked opening and final note
        if not n.startswith(t['Melodic incipit']) or n.split()[-1] != t['Final note']: bad += 1; print('differs from the checked notes', z); continue
        D[int(re.match(r'\d+', z)[0]) // 100][z] = [n, l, BR.get(z, [])]
    O = os.path.join(sys.argv[3], 'site-data', 'melodies'); os.makedirs(O, exist_ok=True)
    for k, d in D.items(): json.dump(d, open(f'{O}/{k}.json', 'w', encoding='utf-8'), ensure_ascii=False, separators=(',', ':'))
    print('melody files', len(D), 'melodies', sum(map(len, D.values())), 'left out', bad)
