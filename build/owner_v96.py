"""DATA v95 -> v96 and Master v16 -> v17 (2026-12-01, owner's answers on the short-title check).
EN Texts: EN-02247 'Sweetest' -> 'Sweetest news my hearing reacheth', EN-02344 'Brethren,' -> 'Brethren, be mod’rate and prepare',
 EN-02153 'All glory' -> 'All glory alone to God on high' (Carver's blog: the import kept only the capitalised first word);
 EN-06466 'Thanksgiving and Supplication' = duplicate of EN-00648, EN-06513 'Hymn in Sickness' = duplicate of EN-03469 (Julian's titles);
 EN-05102 'Capitan Herr Gott' NOT DATA (German line = DE-00617). New DE texts: DE-07856 'Jesus: Du, Reinheitsbad' (Songs of Light 1977 no. 158).
Master: Text incipit filled for 16 tunes, as Zahn prints them (read on the scans 2026-12-01).
Usage: python3 owner_v96.py <DATA v95> <DATA v96> <Master v16> <Master v17> <log.tsv>"""
import openpyxl, sys, csv, re, unicodedata
D95, D96, M16, M17, LOG = sys.argv[1:6]
log = []
def hdr(ws): return {c.value: i + 1 for i, c in enumerate(ws[1])}
def mkey(s):
    s = unicodedata.normalize('NFKD', s.lower()); s = ''.join(c for c in s if not unicodedata.combining(c))
    return ' '.join(re.sub(r'[^a-z ]', ' ', s.replace('’', '').replace("'", '')).split())
NOTE = 'Owner review (2026-12-01)'
d = openpyxl.load_workbook(D95)
ws = d['EN Texts']; H = hdr(ws)
if NOTE not in H: ws.cell(1, ws.max_column + 1).value = NOTE; H = hdr(ws)
FIX = {'EN-02247': 'Sweetest news my hearing reacheth', 'EN-02344': 'Brethren, be mod’rate and prepare', 'EN-02153': 'All glory alone to God on high'}
DUP = {'EN-06466': 'EN-00648', 'EN-06513': 'EN-03469'}
for r in range(2, ws.max_row + 1):
    i = ws.cell(r, H['EN ID']).value
    if i in FIX:
        o = ws.cell(r, H['English first line']).value
        ws.cell(r, H['English first line']).value = FIX[i]; ws.cell(r, H['Match key (EN)']).value = mkey(FIX[i])
        ws.cell(r, H[NOTE]).value = f"First line completed from Carver's Hymnoglypt post (the import kept only the capitalised first word). Was: {o}"
        log.append(['EN Texts', i, 'English first line', o, FIX[i], 'Hymnoglypt post, read 2026-12-01; owner OK'])
    if i in DUP:
        ws.cell(r, H['Duplicate of (EN ID)']).value = DUP[i]
        ws.cell(r, H[NOTE]).value = f"Julian's title of the German hymn, not a first line; the translation is {DUP[i]}. Kept for the record."
        log.append(['EN Texts', i, 'Duplicate of (EN ID)', '', DUP[i], "Julian's title; owner OK"])
    if i == 'EN-05102':
        o = ws.cell(r, H['DE link basis']).value or ''
        ws.cell(r, H['DE link basis']).value = "NOT DATA (owner 2026-12-01): German line from Julian's index (= DE-00617 'Capitan, Herr Gott, Vater mein'), not an English text; kept for the record. Was: " + o
        ws.cell(r, H[NOTE]).value = 'Left out of site and release (German line = DE-00617).'
        log.append(['EN Texts', i, 'DE link basis', o[:60], 'NOT DATA (owner 2026-12-01)', 'German line = DE-00617'])
ws = d['New DE texts']; H = hdr(ws)
if NOTE not in H: ws.cell(1, ws.max_column + 1).value = NOTE; H = hdr(ws)
for r in range(2, ws.max_row + 1):
    if ws.cell(r, H['Text ID']).value == 'DE-07856':
        c = H['First line (KGB 1862 spelling)']; o = ws.cell(r, c).value; n = 'Jesus: Du, Reinheitsbad'
        ws.cell(r, c).value = n; ws.cell(r, H['Match key']).value = mkey(n)
        ws.cell(r, H[NOTE]).value = "As printed in Songs of Light (1977) no. 158 (hymnary.org): 'Jesus: Du, Reinheitsbad'. Was: " + o
        log.append(['New DE texts', 'DE-07856', 'First line', o, n, 'Songs of Light 1977 no. 158 via hymnary; owner OK'])
st = d['Start here']; last = max(r for r in range(1, st.max_row + 1) if st.cell(r, 1).value not in (None, ''))
st.cell(last + 1, 1).value = 'v96 (2026-12-01)'
st.cell(last + 1, 2).value = ("Owner's answers on the short-title check: 3 Carver first lines completed from his blog (EN-02247, EN-02344, EN-02153); "
    "EN-06466 and EN-06513 (Julian's titles) marked duplicates of EN-00648 and EN-03469; EN-05102 (German line) NOT DATA; DE-07856 'Jesus: Du, Reinheitsbad'. "
    "Column 'Owner review (2026-12-01)' in EN Texts and New DE texts. Master v17: headings for 16 Zahn tunes. Log: sources/owner_answers_v96_2026-12-01.tsv.")
d.save(D96)
m = openpyxl.load_workbook(M16); ws = m['Sheet1']; H = hdr(ws)
HEAD = {}
for n in ('721', '722', '723', '724'): HEAD[n] = ('Gedanke, der uns Leben giebt', "Zahn: 'Zu dems. Lied' (= nos. 714–720)")
for n in ('2147', '2148', '2152', '2153'): HEAD[n] = ('Lebt jemand so wie ich, so lebt er …?', "Zahn: '— ?' (the line ends 'jämmerlich' or 'seliglich'; Zahn does not know which)")
for n in ('836', '837'): HEAD[n] = ('[Zu welchem Lied? — text unknown to Zahn]', "Zahn: 'Zu welchem Lied?'")
HEAD['40'] = ('[no text in Zahn; like no. 39, Stabat mater dolorosa]', "Zahn: 'Ähnlich der vorigen Melodie'")
for n in ('748', '2287', '2288', '2449'): HEAD[n] = ('[no text in Zahn]', 'Zahn prints no text')
notes = H.get('Notes')
for r in range(2, ws.max_row + 1):
    n = str(ws.cell(r, H['Zahn no._Original']).value or '').strip()
    if n in HEAD and not ws.cell(r, H['Text incipit']).value:
        ws.cell(r, H['Text incipit']).value = HEAD[n][0]
        if notes:
            o = ws.cell(r, notes).value
            ws.cell(r, notes).value = ((o + ' | ') if o else '') + 'Text incipit added 2026-12-01 from the scan: ' + HEAD[n][1]
        if n in ('721', '722', '723', '724') and 'Text author' in H:
            pass
        log.append(['Master Sheet1', n, 'Text incipit', '', HEAD[n][0], HEAD[n][1] + '; owner OK'])
m.save(M17)
with open(LOG, 'w', newline='', encoding='utf-8') as f:
    w = csv.writer(f, delimiter='\t'); w.writerow(['sheet', 'ID / row', 'column', 'before', 'after', 'reason']); w.writerows(log)
print(len(log), 'changes')
