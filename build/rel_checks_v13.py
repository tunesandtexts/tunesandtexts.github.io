# v13 (2026-12-23): + Thomissøn 1569 as a settings book. The link check now also covers columns such as "Scan page, 1569 (link, …)".
# v12 (2026-12-23): + Landstad 1893 as a settings book.
# v11 (2026-12-22): + labels '▶ nb.no, scan page N' against ?page=N−1 (Thomissøn 1569).
"""(v10, 2026-12-22: + König 1738.)
(v9, 2026-12-22: MDZ labels (▶ MDZ, scan N; ▶ MDZ, p. N; ▶ MDZ, vol. V, p. N) against ?page= with the page offset of each book; Lindeman 1875, Layriz, Eisenach 1854 and Tucher 1848 as settings books.)
(v7, 2026-12-16: scan-page columns of any date ('… scan page (link, YYYY-MM-DD)'); HathiTrust labels ('▶ HathiTrust, scan image N' ↔ &seq=N); koraali.fi columns ('▶ koraali.fi, no. N' ↔ /NNN.html).)
(v6, 2026-12-14: for DATA v195 — scan-page labels checked in every folder and every column named '… scan page (link, 2026-12-14)'; settings pages may come from Berggreen 1853, Bielefeldt 1900, Haeffner 1820 and Kingo's Gradual 1699 too, each book must be a settings source in songbook_links.csv, and each settings URL must be a scan-page link of its source table; these now count as PROBLEMS.)
(v5, 2026-12-14: + the 'Scan page (link, 2026-12-14)' labels against their URLs; songbook_links.csv: no in-copyright book is a settings source; settings_pages.csv only from settings books.)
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

# v5/v6 (2026-12-14)
MDZOFF = {'bsb10590753': 12, 'bsb10590754': -68, 'bsb10590755': 12, 'bsb10525133': 12, 'bsb10524917': 38, 'bsb10525209': 150}   # scan image − printed page, checked on the scans
sb = 0; nsb = 0; scanurls = set()
for f in glob.glob(f'{R}/data/**/*.csv', recursive=True):
    df = pd.read_csv(f, dtype=str, keep_default_na=False)
    for c in [c for c in df.columns if re.search(r'scan page\b[^()]*\(link, \d{4}-\d{2}-\d{2}\)$', c.lower())]:
        for lab, url in zip(df[c], df[c + ' URL']):
            if not lab: continue
            nsb += 1; scanurls.add(url)
            m = re.match(r'▶ archive\.org, scan page (\d+)$', lab); m2 = re.match(r'▶ nb\.no, p\. (\d+)$', lab); m3 = re.match(r'▶ Google Books, p\. (\d+)$', lab); m4 = re.match(r'▶ HathiTrust, scan image (\d+)$', lab)
            m5 = re.match(r'▶ MDZ, scan (\d+)$', lab); m6 = re.match(r'▶ MDZ, (?:vol\. [IV]+, )?p\. (\d+)$', lab); mu = re.match(r'https://www\.digitale-sammlungen\.de/en/view/(bsb\d{8})\?page=(\d+)$', url)
            m7 = re.match(r'▶ nb\.no, scan page (\d+)$', lab)
            ok = (m7 and url.endswith(f'?page={int(m7.group(1)) - 1}')) or (m and f'/page/n{int(m.group(1)) - 1}/' in url) or (m2 and url.endswith(f'?page={int(m2.group(1)) + 1}')) or (m3 and f'pg=PA{m3.group(1)}' in url) or (m4 and url.endswith(f'&seq={m4.group(1)}')) or (m5 and mu and mu.group(2) == m5.group(1)) or (m6 and mu and int(mu.group(2)) - int(m6.group(1)) == MDZOFF.get(mu.group(1)))
            sb += not ok
print('scan-page links', nsb, 'label/URL mismatch', sb); P += sb
kb = 0; nk = 0
for f in glob.glob(f'{R}/data/**/*.csv', recursive=True):
    df = pd.read_csv(f, dtype=str, keep_default_na=False)
    for c in [c for c in df.columns if c.startswith('koraali.fi 1') and c.endswith('(link, 2026-12-16)')]:
        for lab, url in zip(df[c], df[c + ' URL']):
            if not lab: continue
            nk += 1; m = re.match(r'▶ koraali\.fi, no\. (\d+)$', lab)
            kb += not (m and url.endswith(f'/{int(m.group(1)):03d}.html') and c[11:15] in url)
print('koraali.fi links', nk, 'label/URL mismatch', kb); P += kb
B = pd.read_csv(f'{R}/data/sources/songbook_links.csv', dtype=str, keep_default_na=False)
bad = B[(B['Settings link?'] == 'yes') & ~B['Public domain (US)'].str.startswith('yes')]
print('in-copyright books marked as settings source', len(bad)); P += len(bad)
S = pd.read_csv(f'{R}/data/core/settings_pages.csv', dtype=str, keep_default_na=False)
yes = set(B[B['Settings link?'] == 'yes']['Book (as in our data)'])
BOOKS = {'Breitendich': 'Breitendich 1764', 'Foltmar': 'Foltmar 1785', 'Berggreen': 'Berggreen', 'Bielefeldt': 'Bielefeldt 1900', 'Haeffner': 'Haeffner 1820', 'Kingo': 'Kingo Graduale 1699', 'Koralpsalmboken': 'Koralpsalmbok 1697', 'Lindeman': 'Lindeman 1875', 'Layriz': 'Layriz 1849–55', 'Eisenach melody book': 'Eisenach 1854', 'Tucher': 'Tucher 1848', 'König': 'König 1738', 'Landstad': 'Landstad 1893', 'Thomissøn': 'Thomissøn 1569'}
nb = sum(BOOKS.get(x.split(',')[0]) not in yes for x in S['Book and page'])
nu = sum(u not in scanurls for u in S['URL'])
print('settings pages', len(S), 'by book', dict(S['Book and page'].str.split(',').str[0].value_counts()), '| from books not marked as settings source', nb, '| URL not a scan-page link of its table', nu); P += nb + nu
print('PROBLEMS', P)
