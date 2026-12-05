"""DATA v96 -> v97 and Zahn texts and links v12 -> v13 (2026-12-01 late, owner): brackets in first lines.
 - owner's corrections: EN-00709 'Rejoice we all this Easter-tide!', EN-00797 'Sing praises! Sing ye praises to our King!' (Carver);
   DE-05999 'Psallite Regi nostro' is a Latin text (Gottschalk's sequence): '(Latin only, for now)' removed, shown again, EN-00797 linked to it.
 - '(weltl.)' (Zahn's mark for a secular song) moved out of 62 first lines into the note column.
 - names, original-language lines and other first lines in brackets moved into the note column; scanning junk removed.
 - Zahn's alternative words in brackets ('Liebster (Schönster) Immanuel') kept as printed.
Usage: python3 owner_v97.py <DATA v96> <DATA v97> <texts v12> <texts v13> <log.tsv>"""
import openpyxl, sys, csv, re, unicodedata
D1, D2, Z1, Z2, LOG = sys.argv[1:6]
NOTE = 'Owner review (2026-12-01)'
log = []
def mk_en(s):
    s = unicodedata.normalize('NFKD', s.lower()); s = ''.join(c for c in s if not unicodedata.combining(c))
    return ' '.join(re.sub(r'[^a-z ]', ' ', s.replace('’', '').replace("'", '')).split())
def mk_de(s):
    s = re.sub(r'\([^)]*\)', ' ', s or '').lower().replace('ß', 's').replace('’', ' ').replace("'", ' ')
    s = ''.join(ch for ch in unicodedata.normalize('NFKD', s) if not unicodedata.combining(ch))
    s = re.sub(r'[^a-z ]', ' ', s); s = re.sub(r'(.)\1+', r'\1', s)
    return ' '.join(s.split())
# explicit new first line + note, by ID
EXPLICIT = {
 'EN-02512': ('Silent night, holy night', "English line; the German was given first: 'Stille nacht, heilige Nacht!'."),
 'EN-03133': ('Holy, holy, holy', "English line; the German was given first: 'Heilig, heilig, heilig'."),
 'EN-04439': ('Prepare ye the way', "Original: 'Bereitet dem Herrn'."),
 'EN-04973': ('Surrounded with silence', "Original: 'In Stille versunken'."),
 'EN-04974': ('That peace be given', "Original: 'Dass friede werde'."),
 'EN-05110': ('Christ to my heart true joy can give', "Original: 'Mein Herzenstrost' (title)."),
 'EN-05271': ('Jesus! I place my trust in Thee', "Original: 'Mein Herzenstrost' (title)."),
 'DE-06271': ('Freuet euch, ihr Gotteskinder', "Continues: ', preiset …'."),
 'DE-06236': ('Ach Gott! laß dir befohlen sein', "Continues: 'zu diesen bösen Zeiten'."),
 'DE-05980': ('Gloria', "Hymnary title adds: (Spangenberg 1545)."),
 'EN-00709': ('Rejoice we all this Easter-tide!', "Owner 2026-12-01: Carver's translation begins 'REJOICE we all this Easter-tide!' (was 'Alleluia sing')."),
 'EN-00797': ('Sing praises! Sing ye praises to our King!', "Owner 2026-12-01: Carver's translation begins 'SING PRAISES! Sing ye praises to our King!' (was 'Psallite Regi'); translated from the Latin DE-05999."),
 'DE-05999': ('Psallite Regi nostro', "Latin text (Gottschalk's sequence), kept under its DE ID like the other Latin hymns; '(Latin only, for now)' removed (owner 2026-12-01)."),
 'DE-05985': ('Aufdaß wir heut würdiglich', "'(cont.)' removed (scanning/import note)."),
 'DE-06053': ('Weine nicht, Gott lebet noch', "Also given as 'Weine nicht, Gott lebet noch, der…'."),
 'DE-06225': ('Heilger Gott, der du begehrest', "Also begins: 'Heilger Vater, du …'."),
 'DE-06230': ('Mein Herze, rede mir nicht drein', "Also begins: 'Mein Herz, ach! rede …'."),
 'DE-07888': ('Nach dir, O Herr, verlanget mich', "Also given as '… mein Gott, auf den …'."),
 'EN-02807': ('Wake, awake, for night is flying, The watchmen on the height are crying', 'Hymnary title adds: (Composite tr.).'),
 'EN-05113': ('Come, enter Thine own portal', "Julian: tr. Miss Cox (scanning junk 'k' removed)."),
 'EN-05553': ('To me to live is Jesus', 'Julian: tr. F. C. C. (scanning junk removed).'),
 'EN-06138': ('Trembling before Thine awful throne', "Julian: entitled 'Joy in the Forgiveness of Sins' (rest of the sentence removed)."),
 'EN-06990': ("Christ, and 'tis no wonder", "Julian's index (p. 1247 ii) reads 'Christ, and 'tis no wonder' (the bracket was a misread comma)."),
 'EN-07414': ('O God, my plaint I bring Thee', "A dialogue hymn; the first stanza is headed '(Sinner:)'."),
 'DA-0132': ('Christ laa y dødzens bond/.../.../bar oss', "Scanning junk '(lOstr)' removed."),
 'DA-0143': ('Med glæde og fred', "Headed 'Nunc dimittis paa danske' (was the first line: 'Nunc dimittis paa danske (Med glæde og fred)')."),
}
KEEP = {'DE-01145', 'DE-00003', 'DE-05223', 'EN-04844', 'EN-02141', 'DE-01510', 'DE-01871', 'DE-01983', 'DE-02317', 'DE-02377', 'DE-02497',
        'DE-03430', 'DE-03511', 'DE-03547', 'DE-03646', 'DE-04204', 'DE-04212', 'DE-04230', 'DE-04331', 'DE-04647', 'DE-05226', 'DE-05547',
        'DE-05602', 'DE-05617', 'DE-06263', 'DE-06345', 'DE-06384', 'DE-06424', 'EN-05000', 'EN-05262', 'EN-05671', 'EN-07007'}
GERMANIC = re.compile(r'[äöüß]|\b(der|die|das|und|ist|ich|mein|dein|Gott|Herr|ein|zu|mit|wir|Ihr|sie|nicht|Jesu|Du|dir|uns|den)\b|\b(Cristo|nuestro|fuerte|profundo|clamo)\b')
def rule(i, s):
    """return (new first line, note) or None"""
    if i in EXPLICIT: return EXPLICIT[i]
    if i in KEEP or '(' not in s: return None
    m = re.search(r'\s*\.?\s*\(weltl[.,]\)\s*$', s)
    if m: return (s[:m.start()].rstrip(' .'), "Secular song (Zahn's register: 'weltl.').")
    m = re.match(r'^(.*\S)\s*\(([^()]*)\)\s*\(([^()]*)\)\s*$', s)
    if m: return (m.group(1), f"Original: '{m.group(2)}'; hymnary title adds ({m.group(3)}).")
    m = re.match(r'^(.*\S)\s*\(([^()]*)\)\s*$', s)
    if not m: return None
    head, br = m.group(1), m.group(2)
    if br.startswith('= '): return (head, f"Same as '{br[2:]}'.")
    if br in ('Litaniet',): return (head, f"Heading: ({br}).")
    if re.fullmatch(r'Haec est dies', br): return (head, f"Latin: '{br}'.")
    if len(br.split()) <= 3 and not GERMANIC.search(br) and br[0].isupper() or br in ('Brethren Sanctus, P. Herbert', 'Plough Publishing', 'KFR'):
        return (head, f"Hymnary title adds the translator/author: ({br}).")
    if i.startswith('EN-') and GERMANIC.search(head) and not GERMANIC.search(br):
        return (br, f"English line; the German was given first: '{head}'.")
    if i.startswith('EN-'): return (head, f"Original: '{br}'.")
    return (head, f"Also begins: '{br}'.")
def apply(ws, idcol, flcol, keycol, keyfn, H, extra=None):
    if NOTE not in H: ws.cell(1, ws.max_column + 1).value = NOTE; H.update({NOTE: ws.max_column})
    for r in range(2, ws.max_row + 1):
        i = ws.cell(r, H[idcol]).value; s = ws.cell(r, H[flcol]).value
        if not i or not isinstance(s, str): continue
        res = rule(i, s)
        if not res or res[0] == s: continue
        new, note = res
        ws.cell(r, H[flcol]).value = new
        if keycol: ws.cell(r, H[keycol]).value = keyfn(new)
        old = ws.cell(r, H[NOTE]).value
        ws.cell(r, H[NOTE]).value = ((old + ' | ') if old else '') + note + f" Was: {s}"
        if extra: extra(ws, r, H, i)
        log.append([ws.title, i, flcol, s, new, note])
def hdr(ws): return {c.value: i + 1 for i, c in enumerate(ws[1])}
d = openpyxl.load_workbook(D1)
ws = d['EN Texts']; H = hdr(ws)
def en_extra(ws, r, H, i):
    if i == 'EN-00797':
        ws.cell(r, H['Translated from (DE ID)']).value = 'DE-05999'
        o = ws.cell(r, H['DE link basis']).value or ''
        ws.cell(r, H['DE link basis']).value = "confirmed (owner 2026-12-01): Carver's translation of the Latin sequence 'Psallite Regi nostro' (DE-05999) | was: " + o
        log.append(['EN Texts', i, 'Translated from (DE ID)', '', 'DE-05999', 'owner: the source is the Latin text DE-05999'])
apply(ws, 'EN ID', 'English first line', 'Match key (EN)', mk_en, H, en_extra)
ws = d['New DE texts']; H = hdr(ws)
def de_extra(ws, r, H, i):
    if i == 'DE-05999':
        o = ws.cell(r, H['Status']).value or ''
        ws.cell(r, H['Status']).value = "Latin text (owner 2026-12-01): Gottschalk's sequence 'Psallite Regi nostro'; translated by Carver (EN-00797). QC2 round 6 had set it aside as Latin, not German (Carver's post, 2011-08-29)." 
        log.append(['New DE texts', i, 'Status', o[:40], 'Latin text (owner 2026-12-01)', 'shown again'])
apply(ws, 'Text ID', 'First line (KGB 1862 spelling)', 'Match key', mk_de, H, de_extra)
ws = d['Scandinavian texts']; H = hdr(ws)
apply(ws, 'Text ID', 'First line', None, None, H)
st = d['Start here']; last = max(r for r in range(1, st.max_row + 1) if st.cell(r, 1).value not in (None, ''))
st.cell(last + 1, 1).value = 'v97 (2026-12-01)'
st.cell(last + 1, 2).value = ("Brackets in first lines (owner 2026-12-01): EN-00709 and EN-00797 corrected (Carver); DE-05999 'Psallite Regi nostro' shown as a Latin text, "
    "EN-00797 linked to it; translator names, original-language lines and other first lines in brackets moved to 'Owner review (2026-12-01)'; scanning junk removed; "
    "Zahn's alternative words in brackets kept. Zahn texts v13: '(weltl.)' moved out of 62 register lines. Log: sources/owner_answers_v97_2026-12-01.tsv.")
d.save(D2)
z = openpyxl.load_workbook(Z1); ws = z['Texts']; H = hdr(ws)
apply(ws, 'Text ID', 'First line (cleaned)', 'Match key', mk_de, H)
rd = z['README']; rd.cell(rd.max_row + 2, 1).value = ("v13 (2026-12-01): '(weltl.)', Zahn's mark for a secular song, moved out of the first line into 'Owner review (2026-12-01)' (owner).")
z.save(Z2)
with open(LOG, 'w', newline='', encoding='utf-8') as f:
    w = csv.writer(f, delimiter='\t'); w.writerow(['sheet', 'ID', 'column', 'before', 'after', 'note']); w.writerows(log)
import collections; print(len(log), collections.Counter(x[0] for x in log))
