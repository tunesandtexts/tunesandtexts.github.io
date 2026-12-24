"""2026-12-23: the writer of a Danish, Norwegian or Swedish original (or of the older text behind a reworking) for the site.
Taken from the column 'Author (Danish originals recheck 2026-12-08)' of scandinavian_texts.csv, only where no translator is given.
Spellings of one person are joined here; anonymous and unknown writers are left out. Nothing in the data files is changed."""
import re
COL = 'Author (Danish originals recheck 2026-12-08)'
SAME = {
    'Hans Adolph Brorson': ['H. A. Brorson', 'H.A. Brorson', 'Brorson'], 'N. F. S. Grundtvig': ['N.F.S. Grundtvig'],
    'Bernhard Severin Ingemann': ['B. S. Ingemann', 'B.S. Ingemann'], 'Birgitte Boye': ['Birgitte Cathrine Boye'],
    'Magnus Brostrup Landstad': ['M. B. Landstad', 'M.B. Landstad'], 'Wilhelm Andreas Wexels': ['W. A. Wexels', 'W.A. Wexels'],
    'Bertel Christian Ægidius': ['B. C. Ægidius', 'B. K. Ægidius'], 'Caspar Johannes Boye': ['C.J. Boye', 'C. J. Boye'],
    'Haquin Spegel': ['Haqvin Spegel'], 'Johan Nordahl Brun': ['Johan Nordal Brun'], 'Samuel Johan Hedborn': ['S. J. Hedborn', 'Samuel Hedborn'],
    'Jakob Arrhenius': ['J. Arrhenius'], 'Jakob Johan Lund': ['Jakob Lund', 'J. J. Lund'], 'H. A. Timm': ['H.A. Timm'], 'Christian Richardt': ['Chr. Richardt'], 'Mogens Bancke': ['Mogens Banke'],
    'Theodor Vilhelm Oldenburg': ['Theodor Wilhelm Oldenburg', 'Th. V. Oldenburg'], 'C. J. Brandt': ['C.J. Brandt'],
    'Iver Brinch': ['Ivar Diderichsen Brinch'], 'Peder Jensen Roskilde': ['Peder Jenssøn Roeskilde'], 'Elle Andersdatter': ['Ellen Andersdatter'],
    'Niels Johannes Holm': ['Nils Johan Holm', 'N. J. Holm', 'N.J. Holm'], 'Gustaf Ollon': ['Gustaf Ållon'], 'Vilhelm Birkedal': ['Vilh. Birkedal'],
    'Johannes Brunsmand': ['Johan Brunsmand'], 'Hans Olufsen Spandemager': ['Hans Spandemager'], 'Johan Olof Wallin': ['Johan Olaf Wallin'],
    'Bengt Olof Lille': ['Bent Olof Lille'], 'Frans Michael Franzén': ['Frans Mikael Franzén'], 'Jacob Paulli': ['Jakob Paulli'],
    'Carl Boberg': ['Carl  Boberg'], 'Hans Poulsen Resen': ['Hans Povelsen Resen'], 'Hans Christian Andersen': ['H.C. Andersen'],
    'Johan Poppus': ['J. Poppus'], 'Peder Nielsen Kjøge': ['P. N. Kjøge'], 'Lars Beich': ['L. Beich'], 'Rasmus Hansen Reravius': [], 'Arrebo': [],
}
JOIN = {v: k for k, vs in SAME.items() for v in vs}
NOBODY = re.compile(r"^(?:anonymous|unknown|—|-|\?|Svensk\b|Swedish original|Danish\b|German\b|Latin\b|watchman|'D\.S\.'|Kingo or Arrebo)", re.I)
APART = {'Hans Albertsen': 'Albertsen, Hans', 'Hyler Hardenberg': 'Hardenberg, Hyler', 'Heinrich Müller (16th century)': 'Müller, Heinrich (16th century)', 'Johannes Herman': 'Herman, Johannes', 'Georg Werner, d. 1671': 'Werner, Georg (d. 1671)'}   # not Heinrich Albert, not Friedrich von Hardenberg (Novalis): own entries
DOUBT = re.compile(r'\?|probable|ascribed|to confirm', re.I)


def writer(r):
    """-> (names, kind): kind '' = none, 'a' = author, 'p' = probable author, 'o' = author of the older text (a reworking)"""
    v, rel = (r.get(COL) or '').strip(), (r.get('Relation') or '').strip().lower()
    if not v or (r.get('Translator(s)') or '').strip() and not rel.startswith('revision of danish text'):
        return '', ''
    rev = rel.startswith('revision of danish text')
    if not (rev or rel.startswith(('danish original', 'norwegian original', 'swedish original')) and not (r.get('Translated from') or '').strip()):
        return '', ''
    out = []
    for p in v.split(';'):
        p = re.sub(r'\s+', ' ', p).strip()
        if NOBODY.match(p) or re.match(r'(?:tr|rev|Danish tr)\b', p):
            continue
        q = re.sub(r'\s*\([^)]*\)|,\s*(?:bishop|priest)\b.*$|\?', '', p).strip()
        q = JOIN.get(q, q)
        if q and q not in out:
            out.append(q)
    if not out:
        return '', ''
    st = (r.get('Link status') or '').lower()
    return '; '.join(out), 'o' if rev else 'p' if DOUBT.search(v) or st.startswith('check') else 'a'
