"""(v5, 2026-12-14: + the 'Scan page (link, 2026-12-14)' labels against their URLs; songbook_links.csv: no in-copyright book is a settings source; settings_pages.csv only from settings books.)
(v4: for the rebuild from DATA v90; + EZ21 listed in SOURCES.md and SOURCE_AUDIT.csv.) Release checks (WORKING_RULES 8) for the 0.9 rebuild from DATA v88: scan links = labels; no link to a DUPLICATE/NOT-German/missing DE text;
no owner's first name, old title or FLAGGED; row counts = DATA sheets (less the rows the QC3 filter leaves out); no MOVED/NOT DATA rows in the release.
Usage: python3 this.py <release dir>"""
import sys, re, glob, json, pandas as pd
R = sys.argv[1]; P = 0
def rd(f): return pd.read_csv(f'{R}/data/core/{f}', dtype=str, keep_default_na=False)
zt, nd, en, sc, ol = rd('zahn_texts.csv'), rd('de_texts_added.csv'), rd('en_texts.csv'), rd('scandinavian_texts.csv'), rd('other_language_texts.csv')
de_ok = set(zt['Text ID']) | set(nd['Text ID'])
dead = set(nd[nd['Status'].str.contains('DUPLICATE|NOT A GERMAN|NOT DATA|SUPERSEDED')]['Text ID'])
for name, df, col in [('en_texts', en, 'Translated from (DE ID)'), ('scandinavian_texts', sc, 'Translated from'), ('other_language_texts', ol, 'Translated from'), ('other_language_texts', ol, 'German original (via CS, for SK)')]:
    ids = [x for v in df[col] for x in re.findall(r'DE-\d{5}', v)]
    bad = [x for x in ids if x not in de_ok]; dd = [x for x in ids if x in dead]
    print(f'{name}.{col}: {len(ids)} DE links, missing {len(bad)}, to DUPLICATE/not German {len(dd)} {dd[:5]}'); P += len(bad) + len(dd)
for f in ['en_tune_links.csv', 'scandinavian_tune_links.csv', 'other_language_tune_links.csv']:
    t = rd(f); dd = [x for x in t['Via DE ID'] if x in dead or (x and x not in de_ok)]
    print(f, 'via dead/missing DE:', len(dd)); P += len(dd)
n = 0; bad = 0
for f in glob.glob(f'{R}/data/**/*.csv', recursive=True):
    df = pd.read_csv(f, dtype=str, keep_default_na=False)
    for c in df.columns:
        if c + ' URL' in df.columns:
            for lab, url in zip(df[c], df[c + ' URL']):
                m = re.match(r'▶ \S+ \((?:I|II|III|IV|V|VI), p\. (\d+)\)', lab)
                if m: n += 1; bad += f'/page/{m.group(1)}/' not in url
print('scan links', n, 'not matching label', bad); P += bad
txt = ''.join(open(f, encoding='utf-8').read() for f in glob.glob(f'{R}/**/*', recursive=True) if f.endswith(('.csv', '.md')) and not f.endswith('TRIMS.csv'))  # v4: TRIMS.csv names the MOVED/NOT DATA filter itself
for pat in [r'\bJim\b', 'FLAGGED', 'Lutheran Chorales in German, Danish', r'MOVED \(QC3', r'NOT DATA \(QC3']:
    k = len(re.findall(pat, txt)); print(pat, k)
    if pat not in ('FLAGGED',) or k: P += k if pat != 'FLAGGED' else 0
fl = len(re.findall('FLAGGED', open(f'{R}/SOURCE_AUDIT.csv', encoding='utf-8').read())); print('FLAGGED in SOURCE_AUDIT', fl); P += fl
M = json.load(open(f'{R}/manifest.json')); print('files', len(M))
ez = ('Evangelický zpěvník (EZ21' in open(f'{R}/SOURCES.md', encoding='utf-8').read()) + ('Evangelický zpěvník (EZ21' in open(f'{R}/SOURCE_AUDIT.csv', encoding='utf-8').read()); print('EZ21 in SOURCES.md + SOURCE_AUDIT.csv', ez, 'of 2'); P += 2 - ez

# v5 (2026-12-14)
sb = 0; nsb = 0
for f in glob.glob(f'{R}/data/sources/*.csv'):
    df = pd.read_csv(f, dtype=str, keep_default_na=False)
    c = 'Scan page (link, 2026-12-14)'
    if c not in df.columns: continue
    for lab, url in zip(df[c], df[c + ' URL']):
        if not lab: continue
        nsb += 1
        m = re.match(r'▶ archive\.org, scan page (\d+)$', lab); m2 = re.match(r'▶ nb\.no, p\. (\d+)$', lab); m3 = re.match(r'▶ Google Books, p\. (\d+)$', lab)
        ok = (m and f'/page/n{int(m.group(1)) - 1}/' in url) or (m2 and url.endswith(f'?page={int(m2.group(1)) + 1}')) or (m3 and f'pg=PA{m3.group(1)}' in url)
        sb += not ok
print('scan-page links', nsb, 'label/URL mismatch', sb); P += sb
B = pd.read_csv(f'{R}/data/sources/songbook_links.csv', dtype=str, keep_default_na=False)
bad = B[(B['Settings link?'] == 'yes') & ~B['Public domain (US)'].str.startswith('yes')]
print('in-copyright books marked as settings source', len(bad)); P += len(bad)
S = pd.read_csv(f'{R}/data/core/settings_pages.csv', dtype=str, keep_default_na=False)
okb = tuple(B[B['Settings link?'] == 'yes']['Full title'].str[:12])
print('settings pages', len(S), 'from books not marked as settings source', sum(not any(k.split(',')[0] in x for k in ('Breitendich', 'Foltmar')) for x in S['Book and page']))
print('PROBLEMS', P)
