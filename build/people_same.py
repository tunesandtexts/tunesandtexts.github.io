"""2026-12-23: people who stood in the author index two or more times under other spellings.
SAME: (address of the entry that stays, name to show or None, addresses joined to it). Joined only where the names are one name
in another spelling or shorter form and the hymns fit; look-alikes that could be two people are left apart (see NOT_JOINED).
The old addresses keep working: each entry carries them in 'was' and app.js looks there."""
SAME = [
 ('erasmus-alberus', None, ['erasmus-alber']),
 ('michael-altenburg', None, ['m-michael-altenburgij', 'm-michael-altenburgs']),
 ('johann-agricola', None, ['j-agrikola']),
 ('albrecht-herzog-in-preu-en', None, ['albrecht-of-prussia']),
 ('aemilie-juliane-countess-of-schwarzburg-rudolstadt', None, ['amil-juliane-grafin-v-schwarzburg', 'amilia-juliana-countess-of-schwarzburg-rudolstadt']),
 ('anna-sophia-landgrafin-von-hessen', None, ['anna-sophie-landgravess-of-hessia-darmstadt', 'anna-sophie-of-hessia-darmstadt']),
 ('jonathan-friedrich-bahnmaier', None, ['jonathan-friedrich-bahnmeier']),
 ('grafin-benigna-von-reu-ebersdorf', None, ['grafin-benigna-v-reu']),
 ('ambrosius-blarer', None, ['a-blaurer']),
 ('ulrich-bogislaus-von-bonin', None, ['u-b-v-bonin']),
 ('s-bornmeister', 'Simon Bornmeister', ['bornmeister', 'm-s-bornmeister']),
 ('johann-boschenstein', None, ['johann-boschenstain']),
 ('churfurstin-luise-henriette-von-brandenburg', 'Luise Henriette, Kurfürstin von Brandenburg', ['louise-henriette-kurf-v-brandenb']),
 ('sophie-elisabeth-herzogin-zu-braunschweig-luneburg', None, ['sophie-elisabeth-v-braunschweig', 'sophia-elisabeth-von-braunschweig', 'soph-elis-v-braunschweig-wolfenb',
   'sophie-elis-herzogin-v-braunschw-wolfenbuttel', 'sophie-elisab-v-braunschw', 'ba-v-herzogin-sophia-elisabeth', 'ba-von-sophie-elisabeth-herzogin-v-braunschweig']),
 ('christoph-gensch-von-breitenau', None, ['chr-gensch-v-breitenau']),
 ('hermann-heinrich-moritz-brueckner', None, ['herman-h-breuchner']),
 ('fr-r-l-v-canitz', None, ['canitz']),
 ('thomas-v-celano', 'Thomas of Celano', ['celano', 'thom-von-celano', 'thomas-of-celano']),
 ('nathan-chytraus', None, ['nathan-chytraeus']),
 ('johann-friedrich-von-cronegk', None, ['cronegk']),
 ('daniel-von-czepko', None, ['dan-v-czepko']),
 ('ludwig-eberhard-fischer', None, ['eberhard-ludwig-fischer']),
 ('melchior-franck', None, ['melchioris-franci']),
 ('henriette-catharine-von-gersdorf', None, ['h-v-gersdorf']),
 ('novalis', None, ['hardenberg']),
 ('henriette-luise-von-hayn', None, ['henriette-luise-v-hayn']),
 ('johann-hess', None, ['j-hesse']),
 ('sebald-heyden', None, ['sebaldus-heyd', 'heyden']),
 ('bodo-von-hodenberg', None, ['bodo-v-hodenberg']),
 ('niels-johannes-holm', None, ['n-holm']),
 ('konrad-hubert', None, ['conr-huber', 'konr-huber']),
 ('andreas-ingolstaetter', 'Andreas Ingolstätter', ['a-ingolstatter']),
 ('heinrich-isaac', None, ['h-isaak']),
 ('s-ren-jonass-n', None, ['s-ren-jonaesen']),
 ('julius-koebner', None, ['julius-kobner']),
 ('johann-kolross', None, ['kohlrose']),
 ('johann-christoph-kuhnau', None, ['j-c-kuhnau']),
 ('salomo-liscow', None, ['salomo-liscov', 's-liskow']),
 ('e-v-loscher', 'Valentin Ernst Löscher', ['e-loscher']),
 ('m-le-maistre', None, ['le-maistre']),
 ('johann-maukisch', None, ['mankisch']),
 ('martin-moller', None, ['moller']),
 ('claus-mortensen', None, ['klaus-mortens-n']),
 ('balthasar-munter', None, ['balthasar-muenter']),
 ('erdmann-neumeister', None, ['e-neuemister']),
 ('philipp-nicolai', None, ['ph-nikolai']),
 ('ludwig-oeler', None, ['l-oler']),
 ('c-oltze', None, ['c-oeltze']),
 ('georg-osterreicher', None, ['g-oesterreicher']),
 ('francis-okely', None, ['f-okeley']),
 ('arvid-pedersen', None, ['arvid-peders-n']),
 ('g-m-pfefferkorn', 'Georg Michael Pfefferkorn', ['pfefferkorn', 'mich-pfefferkorn']),
 ('christoph-carl-ludwig-von-pfeil', None, ['pfeil', 'l-v-pfeil']),
 ('johann-heinrich-rolle', None, ['j-h-rolle']),
 ('johann-andreas-rothe', None, ['rothe']),
 ('johanna-sophia-grafin-von-schaumburg', 'Johanna Sophia, Gräfin von Schaumburg-Lippe', ['johanne-sophie-grafin-v-schaumburg-lippe']),
 ('mart-kinner-v-scherffenstein', 'Martin Kinner von Scherffenstein', ['m-kinner-von-scherffenstein']),
 ('johann-gottfried-schoener', 'Johann Gottfried Schöner', ['johann-g-schoner']),
 ('schwarzburg-rudolstadt-grafin-ludamilia-elisabeth', None, ['grafin-ludamilie-elisabeth-v-schwarzburg-rudolstadt']),
 ('h-c-von-schweinitz', None, ['h-chr-v-schweinitz']),
 ('nikolaus-selnecker', None, ['nicolaus-selneccer']),
 ('r-c-singleton', None, ['robert-singelton']),
 ('peter-sohren', None, ['pet-sohr', 'p-sohrer']),
 ('friedrich-von-spee', None, ['friedrich-spee']),
 ('joh-kasp-stegmann', 'Johann Kaspar Stegmann', ['j-casp-stegmann']),
 ('kaspar-stieler', None, ['k-von-stieler']),
 ('stolberg-wernigerode-heinrich-ernst-graf-zu', None, ['graf-heinr-ernst-zu-stolberg-wernigerode']),
 ('samuel-urlsperger', None, ['samuel-urslperger']),
 ('magdalene-sybilla-herzogin-v-wurttemberg', None, ['magd-sybilla-herzogin-v-wurttemberg']),
 ('josaphat-weinlein', None, ['j-weinlein']),
 ('wilhelm-andreas-wexels', None, ['wexels', 'landstad-wexels']),
 ('burkhard-wiesenmeyer', None, ['burchard-wiesenmayer']),
 ('herzog-wilhelm-ii-zu-sachsen-weimar', None, ['wilhelm-ii-of-saxe-weimar']),
 ('johann-joseph-winckler', None, ['winckler']),
 ('philipp-von-zesen', None, ['ph-v-zesen', 'philipp-zese']),
 ('casp-ziegler', 'Kaspar Ziegler', ['k-ziegler']),
 ('j-f-zihn', 'Johann Friedrich Zihn', ['johann-friedrich-zinn']),
 ('nikolaus-ludwig-von-zinzendorf', None, ['n-l-count-von-zinzendorf', 'graf-nik-v-zinzendorf']),
 ('g-j-zollikofer', 'Georg Joachim Zollikofer', ['zollikofer']),
]
# (text, from, to): one credit in a bucket of namesakes
MOVE = [('EN-06421', 'nicolai', 'philipp-nicolai'), ('DA-1735', 'nicolai', 'nicolai-brorson'), ('DE-05422', 'strau', 'victor-von-strauss')]
NOT_JOINED = 'Leo / Leon, Backmeister / Bacmeister, Behme / Böhme, Dilliger / Dillinger, Herbe / Herde, Nils Holm / N. J. Holm, S. Ch. / S. G. Bürde, Reusner / Rysner, Schweinitzer / Schwintzer, Weisse / Weissel, Joseph / Josaphat Weinlein, Wagner'

def apply(plist):
    by = {p['slug']: p for p in plist}
    missing, gone = [], set()
    for tid, a, b in MOVE:
        if a in by and b in by and tid in by[a]['t']:
            by[a]['t'].remove(tid); by[b]['t'] = sorted(set(by[b]['t']) | {tid})
        else:
            missing.append((tid, a, b))
    for keep, name, others in SAME:
        if keep not in by:
            missing.append(keep); continue
        k = by[keep]
        for o in others:
            if o not in by:
                missing.append(o); continue
            p = by[o]
            k['t'] = sorted(set(k['t']) | set(p['t'])); k['m'] = sorted(set(k['m']) | set(p['m']))
            k['variants'] = (k['variants'] + [v for v in [p['name']] + p['variants'] if v not in k['variants'] and v != k['name']])[:16]
            k.setdefault('was', []).append(o); gone.add(o)
        if name and name != k['name']:
            if k['name'] not in k['variants']:
                k['variants'] = [k['name']] + k['variants']
            k['name'] = name
            if ',' not in name and ' of ' not in name:
                w = name.split(' von ')
                k['sort'] = (w[1] + ', ' + w[0] + ' von') if len(w) == 2 else name.split()[-1] + ', ' + ' '.join(name.split()[:-1])
            else:
                k['sort'] = name
            k['variants'] = [v for v in k['variants'] if v != name]
    return [p for p in plist if p['slug'] not in gone and (p['t'] or p['m'])], len(gone), missing
