"""2026-12-31 (v296): tunes on the composers' pages.
1. HAND: tunes whose composer Zahn names in words that people_clean.py cannot read ("Text, Mel. and setting by ...", "Bei (von?) ..."); each looked up by hand.
2. field 'd' of a person: [tune, other Zahn number, 'p' if probable] = tunes whose composer Zahn names only under another number with the same melody
   (column 'Composer from the same melody under another number (2026-12-31)'). Our conclusion, so kept apart from 'm'."""
import re
HAND = {'Heinrich Georg Neuß': '109', 'Nikolaus Selnecker': '159', 'Melchior Vulpius': '167 2505', 'Johann Balthasar Rein': '279', 'Bartholomäus Gesius': '414 1392 2593 4373',
        'Johann Christian Kittel': '722 2703', 'Samuel Christoph Stötzer': '1105', 'Nikolaus Hasse': '1250', 'Christian Friedrich Witt': '1470 1475', 'Johann Balthasar König': '1489',
        'Joachim Neander': '1797 2216 3540 3732', 'Johannes Thommen': '2110', 'Johann Heinrich Böhner': '2546', 'Melchior Franck': '2569', 'Johann Crüger': '2666', 'Anton Ernst Kopp': '2819',
        'Johann Georg Nicolai': '2838', 'Gottfried Vopelius': '3575', 'Wolfgang Carl Briegel': '3696', 'Friedrich Mergner': '4122', 'Johann Wolfgang Franck': '4158 5075',
        'Johann Joseph Klein': '4236', 'Christian Gregor': '4332', 'Cyriakus Schneegaß': '4503', 'Johann Hermann Schein': '4572', 'Erhard Bodenschatz': '4888', 'Johann Stobäus': '5740',
        'Benjamin Praetorius': '5802a', 'Daniel Vetter': '6634', 'Johann Georg Hille': '7341a', 'Joachim Burmeister': '8630b', 'Johann Georg Stötzel': '8765'}


def apply(plist, tunes):
    by = {}
    for p in plist: by.setdefault(p['name'], []).append(p)
    miss = []; nh = nd = 0; ids = {t[0] for t in tunes}
    for n, s in HAND.items():
        for no in s.split():
            if len(by.get(n, [])) != 1 or no not in ids: miss.append((n, no)); continue
            if no not in by[n][0]['m']: by[n][0]['m'] = sorted(by[n][0]['m'] + [no]); nh += 1
    done = set()
    for t in tunes:
        m = re.match(r'(.*) \(Zahn (\d+[a-z]*)(, probable)?\)$', t[24] or '')
        if not m or t[0] in done: continue
        done.add(t[0]); c = [p for p in by.get(m[1], []) if m[2] in p['m']]
        if len(c) != 1: miss.append((t[0], t[24])); continue
        if t[0] in c[0]['m']: continue   # already on the page
        c[0].setdefault('d', []).append([t[0], m[2], 'p' if m[3] else '']); nd += 1
    return nh, nd, miss
