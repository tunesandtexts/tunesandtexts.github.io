"""2026-12-16 (release 1.0): a simple data feed — one JSON file per record, built from site-data/*.json.
  api/index.json                 what is here, counts, build date, licence
  api/text/<ID>.json             a text: first line, language, author, meter, year, copyright guidance, original, translations, tunes, Nordic tunes, hymnals
  api/tune/<Zahn no>.json        a Zahn tune: Zahn's data, opening notes, scan link, texts, Nordic names, source no.
  api/nordic/<ID>.json           a Nordic tune: names, sources, texts
  api/source/<no>.json           a source in Zahn's list (vol. 6)
Usage: python3 api_feed.py <repo dir>   (run after build_site_data.py)"""
import json, os, sys, shutil, re
R = sys.argv[1]; SD = os.path.join(R, 'site-data'); A = os.path.join(R, 'api')
ld = lambda n: json.load(open(os.path.join(SD, n), encoding='utf-8'))
texts, tunes, links, appear, hym, meta = ld('texts.json'), ld('tunes.json'), ld('links.json'), ld('appear.json'), ld('hymnals.json'), ld('meta.json')
nordic = ld('nordic.json') if os.path.exists(os.path.join(SD, 'nordic.json')) else {'t': [], 'z': {}}
zs = ld('zsources.json') if os.path.exists(os.path.join(SD, 'zsources.json')) else []
SITE = 'https://tunesandtexts.github.io/'
BADGE = {'p': 'probable', 'c': 'check', 'x': 'rejected', '': 'from the source'}
REL = {'own': "melody in Zahn's register", 'supp': "melody in Zahn's supplement", 'also': 'also sung to (Zahn register)',
       'struct': "melody of the original (Zahn's register)", 'structalso': 'also sung to, via the original', 'sung': 'sung to (named in a hymnal or source)',
       'printed': 'printed with this tune in a hymnal', 'variant': 'variant chosen by its opening notes'}
PD = {'pd': 'public domain', 'pd70': 'likely public domain (life + 70)', 'cr': 'probably in copyright', '': 'not known'}
if os.path.isdir(A): shutil.rmtree(A)
for d in ('text', 'tune', 'nordic', 'source'): os.makedirs(os.path.join(A, d))
def safe(x): return re.sub(r'[^A-Za-z0-9._-]', '_', x)
def w(path, obj):
    with open(os.path.join(A, path), 'w', encoding='utf-8') as f: json.dump(obj, f, ensure_ascii=False, separators=(',', ':'))
T = {t[0]: t for t in texts}; kids = {}
for t in texts:
    if t[5]: kids.setdefault(t[5], []).append(t[0])
byText, byTune = {}, {}
for l in links:
    byText.setdefault(l[0], []).append(l); byTune.setdefault(l[1], []).append(l)
apBy = {}
for a in appear: apBy.setdefault(a[0], []).append(a)
H = {h['code']: h for h in hym}
ntBy = {}
for n in nordic['t']:
    for x in n[10]: ntBy.setdefault(x[0], []).append({'id': n[0], 'name': n[1], 'from': x[1], 'url': f'{SITE}api/nordic/{n[0]}.json'})
for t in texts:
    tid = t[0]
    rec = {'id': tid, 'url': f'{SITE}#text-{tid}', 'language': t[1], 'first_line': t[2], 'author_credit': t[3] or None, 'meter': t[4] or None,
           'year': t[8] or None, 'year_is_latest_possible': 'yb' in (t[7] or []), 'copyright_guidance': PD.get(t[10] if len(t) > 10 else '', 'not known'),
           'original': ({'id': t[5], 'first_line': T[t[5]][2] if t[5] in T else None, 'link': BADGE.get(t[6], t[6]), 'basis': t[9] or None,
                         'url': f'{SITE}api/text/{safe(t[5])}.json'} if t[5] else None),
           'translations': [{'id': k, 'language': T[k][1], 'first_line': T[k][2], 'url': f'{SITE}api/text/{safe(k)}.json'} for k in sorted(kids.get(tid, []))],
           'tunes': [{'zahn': l[1], 'relation': REL.get(l[2], l[2]), 'link': BADGE.get(l[3], l[3]), 'url': f'{SITE}api/tune/{safe(l[1])}.json'} for l in byText.get(tid, []) if l[3] != 'x'],
           'nordic_tunes': ntBy.get(tid, []),
           'hymnals': [{'hymnal': H[a[1]]['name'] if a[1] in H else a[1], 'code': a[1], 'number': a[2], 'scan': a[7] or None} for a in apBy.get(tid, [])]}
    el = [{'first_line': e[0], 'credit': e[1] or None, 'url': e[2] or None, 'certainty': 'probable' if e[3] else 'confirmed', 'id': e[4] or None} for f in (t[7] or []) if isinstance(f, dict) and 'en' in f for e in f['en']]
    if el:
        rec['english_translations_of_this_text'] = el   # 2026-12-26
    w(f'text/{safe(tid)}.json', rec)
for u in tunes:
    no = u[0]
    rec = {'zahn': no, 'url': f'{SITE}#tune-{no}', 'volume': u[1], 'page': u[2], 'meter_type': u[3], 'syllables': u[4], 'text_in_zahn': u[5],
           'text_author': u[6] or None, 'composer': u[7] or None, 'first_source': u[8] or None, 'year': u[9] or None, 'key_signature': u[10] or None,
           'time': u[11] or None, 'opening_notes': u[12] or None, 'opening_notes_confidence': u[13] or None, 'scan': u[16] or None,
           'source_no': (u[18] if len(u) > 18 and u[18] else None), 'texts': [{'id': l[0], 'relation': REL.get(l[2], l[2]), 'link': BADGE.get(l[3], l[3])} for l in byTune.get(no, []) if l[3] != 'x'],
           'nordic_names': [{'name': x[0], 'source': x[1], 'status': x[2]} for x in nordic['z'].get(no, [])]}
    sm = [{'zahn': m[0], 'how': m[1] or 'the same notes', 'url': f'{SITE}api/tune/{safe(m[0])}.json'} for m in re.findall(r'(\d+[a-z]*)(?: \(([^)]*)\))?(?:, |$)', u[23] if len(u) > 23 else '')]
    if sm: rec['same_melody'] = sm   # 2026-12-31
    if len(u) > 24 and u[24]: rec['composer_from_same_melody'] = u[24]
    if len(u) > 25 and u[25]: rec['older_source_from_same_melody'] = u[25]
    w(f'tune/{safe(no)}.json', rec)
for n in nordic['t']:
    w(f'nordic/{n[0]}.json', {'id': n[0], 'url': f'{SITE}#ntune-{n[0]}', 'name': n[1], 'other_names': n[2], 'tradition': n[3], 'earliest_source': n[4] or None,
                              'sources': n[5] or None, 'origin': n[6] or None, 'compared_with_zahn': n[7] or None, 'possible_zahn': n[8] or None,
                              'opening_notes': n[9] or None, 'texts': [{'id': x[0], 'from': x[1]} for x in n[10]]})
for s in zs:
    w(f'source/{safe(s[0])}.json', {'no': s[0], 'url': f'{SITE}#source-{s[0]}', 'year': s[1], 'short_title': s[2], 'title': s[3], 'compiler': s[4] or None,
                                    'place': s[5] or None, 'printer': s[6] or None, 'edition': s[7] or None, 'kind': s[8], 'copy_zahn_saw': s[9] or None,
                                    'remarks': s[10] or None, 'zahn_vol6_page': s[11], 'scan': s[13] or None})
idx = {'name': 'Tunes and Texts — data feed', 'built': meta.get('built'), 'release': meta.get('release'), 'base': meta.get('base'),
       'licence': "CC0 1.0 for the project's own work (IDs, links, decisions, readings); values from sources remain subject to their terms (see SOURCES.md)",
       'records': {'text': len(texts), 'tune': len(tunes), 'nordic': len(nordic['t']), 'source': len(zs)},
       'patterns': {'text': f'{SITE}api/text/<text ID>.json', 'tune': f'{SITE}api/tune/<Zahn no.>.json', 'nordic': f'{SITE}api/nordic/<Nordic tune ID>.json',
                    'source': f'{SITE}api/source/<Zahn source no.>.json'},
       'note': 'One JSON file per record; the same data as the website and the CSV files in data/. No hymn texts, only first lines and credits.'}
w('index.json', idx)
tot = sum(len(f) for _, _, f in os.walk(A)); sz = sum(os.path.getsize(os.path.join(d, x)) for d, _, f in os.walk(A) for x in f)
print('api files', tot, 'bytes', sz)
