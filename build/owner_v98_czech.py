"""DATA v97 -> v98 (2026-12-04): accents restored on the 236 Czech first lines (CS-0001..0236), which came
from the hymnary.org CSPD1952 export (Cithara Sanctorum, 1952) without diacritics and partly misread.
Method: each word matched to a Czech word-frequency list (FrequencyWords, OpenSubtitles 2018) for its
accented form, then every line read through by Claude: Tranoscius spellings kept (uo for ů, 'jenžs',
'-ž' particles, 'všickni'), misreadings corrected where the reading is clear (e.g. 'chvßla' -> 'chvála',
'sivota' -> 'života'); 21 lines marked 'reading uncertain' to check against the print.
Usage: python3 owner_v98_czech.py <DATA v97> <DATA v98> <cs_final.json> <log.tsv>"""
import openpyxl, sys, json, csv, re, unicodedata
D1, D2, F, LOG = sys.argv[1:5]
j = json.load(open(F)); final, unsure = j['final'], set(j['unsure'])
final['CS-0117'] = 'Nechte dítek jít ke mně'
def asc(s): return re.sub(r'[^a-z]', '', ''.join(c for c in unicodedata.normalize('NFKD', s) if not unicodedata.combining(c)).lower().replace('ß', 'a'))
d = openpyxl.load_workbook(D1); ws = d['Other-language texts']
H = {c.value: i + 1 for i, c in enumerate(ws[1])}
for col in ('First line before accents (2026-12-04)', 'Accents restored (2026-12-04)'):
    if col not in H: ws.cell(1, ws.max_column + 1).value = col; H[col] = ws.max_column
log = []
for r in range(2, ws.max_row + 1):
    i = ws.cell(r, H['Text ID']).value
    if i not in final: continue
    old = ws.cell(r, H['First line']).value; new = final[i]
    if old == new: continue
    if i in unsure: basis = 'restored; the line was misread in the source and this reading is uncertain — check against the print'
    elif asc(old) != asc(new): basis = 'restored; a misreading in the source corrected'
    else: basis = 'restored (letters unchanged)'
    if i == 'CS-0065': basis += '; same as EZ21 no. 1 heading form'
    ws.cell(r, H['First line']).value = new
    ws.cell(r, H['First line before accents (2026-12-04)']).value = old
    ws.cell(r, H['Accents restored (2026-12-04)']).value = basis + ' (Claude 2026-12-04; Tranoscius spellings kept)'
    log.append([i, old, new, basis])
st = d['Start here']; last = max(r for r in range(1, st.max_row + 1) if st.cell(r, 1).value not in (None, ''))
st.cell(last + 1, 1).value = 'v98 (2026-12-04)'
st.cell(last + 1, 2).value = (f"Accents restored on {len(log)} Czech first lines (Other-language texts; old values in 'First line before accents (2026-12-04)'); "
    f"{sum(1 for x in log if 'uncertain' in x[3])} misread lines marked uncertain. Log: sources/czech_accents_v98_2026-12-04.tsv.")
d.save(D2)
with open(LOG, 'w', newline='', encoding='utf-8') as f:
    w = csv.writer(f, delimiter='\t'); w.writerow(['Text ID', 'before', 'after', 'basis']); w.writerows(log)
print(len(log), 'lines;', sum(1 for x in log if 'uncertain' in x[3]), 'uncertain;', sum(1 for x in log if 'corrected' in x[3]), 'misreadings corrected')
