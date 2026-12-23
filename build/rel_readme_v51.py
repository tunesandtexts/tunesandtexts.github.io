# v51 (2026-12-23): Zahn texts v26.
# v50 (2026-12-23): DATA v250, Zahn texts v26.
# v49 (2026-12-23): Zahn texts v24 (first printings from Fischer).
# v48 (2026-12-23): + Recent-changes line for DATA v248 and Zahn texts v23.
# v47 (2026-12-23): + Recent-changes line for DATA v246, Master v20 and Zahn texts v22.
# v42 (2026-12-23): + Recent-changes line for DATA v241 (rest of the Danish check rows, Hans Thomissøn).
# v41 (2026-12-23): + Recent-changes line for DATA v240 (Danish check rows, translators from Skaar).
# v40 (2026-12-23): + Recent-changes line for DATA v239 (last open hymns in Guldberg 1778).
# v39 (2026-12-23): + Recent-changes line for DATA v238 (last Landstad numbers in Skaar; Boye and Lund in Guldberg 1778).
# v38 (2026-12-23): + Recent-changes line for DATA v237 (Landstad numbers missed in Skaar).
# v37 (2026-12-23): + Recent-changes line for DATA v236 (Norwegian check rows, Skaar).
# v36 (2026-12-23): + Recent-changes line for DATA v235 (Danish check rows of Pontoppidan 1740).
# v35 (2026-12-23): + Recent-changes line for DATA v234 and the writers on the site.
# v34 (2026-12-23): + Recent-changes line for DATA v233 (Landstad originals from Skaar).
# v33 (2026-12-23): + Recent-changes line for DATA v232 (Guldberg originals).
# v32 (2026-12-23): + Recent-changes line for DATA v231 (Thomissøn 1569 melodies).
# v31 (2026-12-23): + Recent-changes line for DATA v230 (Landstad 1893).
# v30 (2026-12-22): + Recent-changes line for DATA v229 (Thomissøn 1569 in full).
# v29 (2026-12-22): + Recent-changes line for DATA v228 (Landstad 1869 in full).
# v28 (2026-12-22): + Recent-changes line for DATA v227 (Kingo 1699 in full); counts of v226 after the merges.
# v27 (2026-12-22): + Recent-changes line for DATA v226 (Guldberg 1778 in full).
# v26 (2026-12-22): + Recent-changes lines for the digitized source books and the untranslated filter.
# v25 (2026-12-22): + Recent-changes line for the spelling search.
# v24 (2026-12-22): + Recent-changes line for DATA v225 (Schrader checks).
# v23 (2026-12-22): + Recent-changes line for DATA v224 (König 1738).
# v22 (2026-12-22): + Recent-changes line for DATA v223, master v19, Zahn texts v20.
# v21 (2026-12-22): + Recent-changes line for DATA v222 (Schrader 1731).
# v20 (2026-12-22): + Recent-changes line for DATA v219-v221; the QC line names the current DATA version.
import os
"""v17 (2026-12-16): release 1.0 work — Recent changes line for the site (Nordic tune index, Zahn's sources, open questions, originals); a Scope section with the 1900 cut-off and the count of originals by language and date.
v16 (2026-12-16): Recent changes line for DATA v214–v215.
v15 (2026-12-16): Recent changes line for DATA v214.
v14 (2026-12-16): Recent changes line for DATA v212–v213.
v13 (2026-12-16): Recent changes line for DATA v212.
v12 (2026-12-16): Recent changes line for DATA v210–v211.
v11 (2026-12-16): Recent changes line for DATA v208–v209.
v10 (2026-12-16): Recent changes line for DATA v207.
v9 (2026-12-16): Recent changes line for DATA v206.
v8 (2026-12-16): Recent changes line for DATA v205 (HathiTrust page links).
v7 (2026-12-16): + Recent changes line for DATA v204 (links into scans and texts).
v6 (2026-12-15): + Recent changes line for DATA v203 (12 more originals of Icelandic hymns named).
v5 (2026-12-15): + Recent changes line for DATA v202 (Icelandic Sálmabók 1886).
v4 (2026-12-14): + Recent changes line for DATA v196–v198 (Polish, Lithuanian and Greenlandic texts of German origin); counts of LT- and KL- rows.
v3 (2026-12-14): + Recent changes line for DATA v195 (settings pages from Berggreen 1853, Bielefeldt 1900, Haeffner 1820 and Kingo's Gradual 1699).
v2 (2026-12-14): + Recent changes for DATA v99–v194 (scan-page links, songbook list, DDS 1953, the Nordic and dating work); the
"What this is" counts and the file table are recomputed from the CSVs and manifest.json; a line on the checks since v99.
README top, rewritten for readers (2026-12-04, wording clean-up): a two-sentence status, a dated list of
recent changes, and the quality-control detail moved into its own short section. Idempotent: run after
rel_docs_patch and again after rel_postpatch_v2 (which re-adds the old 'New in this build' / 'Update' lines).
Usage: python3 rel_readme_v1.py <release dir> <DATA v> <master v> <texts v> <date>"""
import sys, re
R, DV, MV, TV, DATE = sys.argv[1:6]
f = f'{R}/README.md'; s = open(f, encoding='utf-8').read()
head = f"""# Tunes and Texts: Lutheran Hymns in German, Scandinavian and English

Release 0.9, provisional and under review: built {DATE} from the working database DATA v{DV}, Zahn master v{MV} and Zahn texts and links v{TV}. Links marked *probable* or *check* may still change. The sources it draws on have been invited to send corrections; release 1.0, with a DOI, follows the review.

Compiled by John Hutchins.

## Recent changes
- **2026-12-23 (DATA v250, Zahn texts v26):** **Dates for undated German texts:** Zahn's notes on the melodies name the texts a book prints under each of them. Read text by text, they give more than 1,200 German texts a dated book ("by 1635"), and Fischer's *Kirchenlieder-Lexicon* names a first or earlier printing of about 440 more; Fischer–Tümpel, Wackernagel and the first editions of Gellert, Klopstock, Münter and Scheffler date about 110 more. Some 340 of these were dated before only by the writer's death; 14 writers were added from it. The dates say when a text was in print at the latest, not when it was written. **Lobwasser's psalms** are now dated by his psalter of 1573, not by the older French melodies. **24 Danish hymns** that were listed twice, most of them in old and in newer spelling, were joined.
- **2026-12-23 (DATA v246–v247, Zahn tunes v20, Zahn texts v22):** The last 41 Norwegian and Nynorsk hymns whose German writer was named but whose German hymn was not linked: 35 now have their original. Eight German hymns were added. Brorson's *Troens rare Klenodie*, all 283 hymns, was checked against the notes of L. J. Koch's edition (1951–53): 90 entries are now confirmed, *Det koster ei for megen Strid* had been linked to the wrong German hymn, and four German hymns listed twice were joined. **Years of German texts corrected:** About 1,150 texts in Zahn's register have no melody of their own, and the site had shown the year of a borrowed melody as if it were theirs. A German text now shows only a year it can be tied to (its own melody, the writer's death, Schrader's hymnal of 1731, or the first dated translation), always as "by". **Writers corrected:** seven hymns and six melodies of Heinrich Georg Neuß (1654–1716) had been given to Eleonore of Reuss (1835–1903) through a misread letter, and the melodies of Martin Schneider (1667) to Martin Gotthard Schneider (1930–2017). 46 writers were added from Fischer's *Kirchenlieder-Lexicon*.
- **2026-12-23 (DATA v245):** The 51 Danish hymns whose German writer or title was known but whose German hymn was not linked. 39 now have their original. Three turned out to be single stanzas of hymns already listed. Six German hymns were added, among them Zinzendorf's *Der Glaube bricht durch Stahl und Stein*. One text filed as Danish is Swedish.
- **2026-12-23 (DATA v244):** The 39 Swedish hymns whose German writer was known but whose German hymn was not linked. 37 now have their original, most of them read in J. W. Beckman's history of the hymnal of 1819, which prints the German texts. Fifteen German hymns were added, six of them by Balthasar Münter. One Swedish hymn is probably J. O. Wallin's own.
- **2026-12-23 (DATA v243):** The last open hymns of the Swedish hymnal of 1819, read in J. W. Beckman's history of that hymnal. Three hymns that had been taken for later forms of older ones are new texts by J. O. Wallin; eleven are older hymns that he reworked. Five German originals were added, among them Balthasar Münter's *Wie ein Adler fleucht zur Speise*.
- **2026-12-23 (DATA v242):** Where the hymns of the Swedish hymnal of 1695 come from. L. Högmarck's Psalmopoeographia (1736), the first book on that hymnal, was read on the page pictures of Project Runeberg, and its word on 216 hymns is now in the data. More than 200 Swedish texts that had been marked 'check' are settled as translations or as Swedish originals; where the sources disagree, the page says so. Six German texts were added. The author index had joined people with similar names: Johann Heermann, Johannes Olearius and Christian Weise now have their own pages.
- **2026-12-23 (DATA v241):** The remaining Danish hymns marked 'check' were looked up. Two German links were wrong and are corrected (*Gud lod røst af skyen lyde*, *Hvad gaaer mig verden an*); *Jeg ved et evigt Himmerig* is now tied to its German counterpart; eight pieces of 1569–73 stay open. Hans Thomissøn is named as translator of thirty more hymns.\n- **2026-12-23 (DATA v240):** Danish hymns whose origin was in doubt were looked up through the register of Skaar's *Norsk Salmehistorie*. Three are Arrebo's or Hellevad's; «Ære, lof, priis og herlighed» is tied to «Sei Lob, Ehr, Preis und Herrlichkeit» and «I alskens fare» to Nathan Chytraeus; thirteen other Danish translations now name their translator (K. A. Erikssøn, B. C. Ægidius, Hans Ravn).\n- **2026-12-23 (DATA v239):** The last hymns of Guldberg's hymnal (1778) without a writer or origin are settled: two are older hymns with a new first line (by Brorson and Birgitte Kaas), one is a stanza by Brorson, one is by Johan Vibe, one by B. G. Sporon, one a reworking by Birgitte Boye, and one goes back to Balthasar Münter's «Zitternd, doch voll sanfter Freuden». Three more hymns there, not looked into before, also have their origin now.
- **2026-12-23 (DATA v238):** Skaar's *Norsk Salmehistorie* names the writers of 118 hymns new in Guldberg's hymnal (1778) that had none: 111 by Birgitte Boye, five by Jakob Johan Lund, one by Kingo, and one translated by Boye from Balthasar Münter. The remaining hymns of Landstad's hymnal (1869) were read up there too. On the site, hymns translated from Latin and other languages now show the translator as translator, not as author.
- **2026-12-23 (DATA v237):** Thirty more hymns of Landstad's hymnal (1869) were read up in Skaar's *Norsk Salmehistorie*. Six of them now have their German original, among them «Vor Jesus kan ei noget Herberg finde» («Das Jesulein kann keine Herberg finden») and «Jeg gaar til fjerne Lande» («In allen meinen Taten»); «Gjør Døren høi» is Landstad's own translation; Niels Pedersen is named as the writer of «Naar jeg betænker den tiid og stund». For 33 others Skaar names the same writer and source as this site.
- **2026-12-23 (DATA v236):** Twenty-three Norwegian hymns whose origin was open were read up in Skaar's *Norsk Salmehistorie* (1879–80). Eight are confirmed as Landstad's own; eleven rework older texts, now with the writer where he is known (Bybjerg, Frantzen, Anna Borrebye, Samuel Bruun); «Saa sandt jeg lever, siger Gud» is now tied to Heermann's «So wahr ich lebe, spricht dein Gott», and «Send mig Vinger, vær nu snar» to «Flügel her, nur Flügel her» by Ämilie Juliane.
- **2026-12-23 (DATA v235):** Thirteen Danish hymns of Pontoppidan's hymnal (1740) whose origin was open were looked up again. Two turned out to be translations: «O! trofaste hierte» (from «O gläubig Herz, gebenedei») and «Opløs du dog, min Gud! de baand» (from «Entbinde mich, mein Gott»); «Nu er født os Jesus Christ» comes from the Latin; «O! JEsu, Frelser kiere» is by Jens Pedersøn. Seven are still open.
- **2026-12-23 (DATA v234):** The pages of Danish, Norwegian and Swedish originals now show who wrote the hymn, and these writers have pages in the author index. The new hymns of Guldberg's hymnal (1778) still without an original were compared with the German hymnal of St. Petri church, Copenhagen (1760): no new originals were found; 25 of them retell a Bible passage, which is now noted.
- **2026-12-23 (DATA v233):** The six hymns of Landstad's hymnal (1869) whose originals were open now have them, from J. N. Skaar, *Norsk Salmehistorie* (1879–80): three go back to German texts (nos. 46, 74, 364), one to Grundtvig's version of Stockmann's *Jesu Leiden, Pein und Tod* (341), and two are reworkings of older Danish hymns (491 by Jens Pedersøn, 1676; 495 by B. K. Ægidius, 1717). Guldberg no. 151 also has its German original now.
- **2026-12-23 (DATA v232):** The German originals of 19 hymns in Guldberg's hymnal of 1778 were found by reading the stanzas side by side: 11 after Gellert, 6 after Balthasar Münter and 2 after Paul Gerhardt (all *probable*); most are translations by Birgitte Boye. Four German texts are new. For the rest of the hymns new in 1778 no German original was found; many may be Danish hymns by Birgitte Boye.
- **2026-12-23 (DATA v231):** The melodies in Hans Thomissøn's hymnal of 1569 are now a settings source: 121 openings were read on the scan and 94 of them agree with a Zahn tune (*probable*), so those tune pages link to the page of 1569 (`data/sources/thomisson_1569_hymns.csv`). Some stand there years before the first source Zahn names, such as the tunes of *Wenn wir in höchsten Nöten sein* and *Hilf Gott, daß mirs gelinge*.
- **2026-12-23 (DATA v230):** The Norwegian hymnal with music of 1893 (*M. B. Landstads Kirkesalmebog*, three-part settings by Chr. Cappelen and Olaf Paulus) is a new settings source: 190 melodies with the source each is credited to and its page, 90 of them tied to a Zahn tune (*probable*), so those tune pages now link to it (`data/sources/landstad_1893_melodies.csv`).
- **2026-12-22 (DATA v229):** Hans Thomissøn's *Den danske Psalmebog* of 1569, the first official hymnal of Denmark and Norway, is listed in full: 268 pieces, 258 of them tied to a text here, each linked to its page in the scan of the original at the National Library of Norway (`data/sources/thomisson_1569_hymns.csv`). Pairs of hymns that begin with the same words were told apart on the scan.
- **2026-12-22 (DATA v228):** M. B. Landstad's *Kirkesalmebog* of 1869, the hymnal of the Church of Norway, is listed in full: 634 numbers, each with its first line, writers, melody heading, tune and a link to its page in the edition with music of 1893, which keeps the numbers (`data/sources/landstad_1869_hymns.csv`). 620 of the hymns were already here; 13 are new to this collection, and the Litany is no hymn text. Three hymns tied to the wrong text by a short first line were put right.
- **2026-12-22 (DATA v227):** Thomas Kingo's hymnal of 1699, the first one ordered for the churches of Denmark and Norway, is listed in full from the register of its *Gradual*: 299 hymns, each linked to its page there, where words and melody are printed, and to its page in the later hymnal (`data/sources/kingo_1699_hymns.csv`). All but three were already here; 114 Danish texts now have the earlier date 1699. The register of Pontoppidan's hymnal of 1740 completed 50 first lines that were cut short, separated hymns that shared an ID, and showed that 15 entries were doubles.
- **2026-12-22 (DATA v226):** Guldberg's hymnal of 1778 (*Psalme-Bog, eller En Samling af gamle og nye Psalmer*), the book Danish and Norwegian churches used after Pontoppidan's, is listed in full: 438 hymns, each with its number, first line, melody heading and a link to its page in the scan of the 1779 printing (`data/sources/guldberg_1778_hymns.csv`). 285 of them were already here; 152 are new to this collection, most of them probably by Birgitte Boye, who wrote or translated 148 of the hymns that were new in 1778.
- **2026-12-22, Zahn's source books:** 271 more of the hymnals Zahn worked from are linked to scans at the Bavarian State Library (`data/core/zahn_source_scans.csv`), 364 in all, which are the first source of 5,507 of his tunes. For 2,122 more tunes the link goes to the page itself (`data/core/zahn_tune_source_pages.csv`): 526 by the page Zahn gives, 1,596 by hymn number, found by searching the scan's text and marked probable (39 of 40 looked at were right).
- **2026-12-22, finding untranslated hymns:** Advanced search can now list originals with no English translation, or with none at all, and the Never translated page starts with every original, not only those with a Zahn tune of their own.
- **2026-12-22, search:** the search box now also finds other spellings (Hertz and Herz, giebt and gibt, Hvad and Vad, rike and rige), words written together or apart, and first lines as other hymnals print them. These come in a group of their own below the ordinary matches.
- **2026-12-22 (DATA v225):** The 54 lines of Schrader's register (1731) that were left open have been read on their pages: 41 are tied to a German text, 12 are hymns not in this collection, 1 is still open. One of them is the original of John Wesley's *O Thou, to whose all-searching sight*: Zinzendorf's *Seelenbräutigam, o du Gottes Lamm* (added), which had been mixed up with Drese's *Seelenbräutigam, Jesu, Gottes Lamm*.
- **2026-12-22 (DATA v224):** J. B. König's *Harmonischer Lieder-Schatz* (Frankfurt 1738, melody and figured bass) is linked tune by tune on the Bavarian State Library's scan (`data/sources/koenig_1738_melodies.csv`): 361 tunes by the page Zahn gives, and 317 more, marked *probable*, found by a program that compared König's headings and printed notes with Zahn's first lines and openings. German texts added by this project now show their year; "by 1738" means it is from that year at the latest. The site has a light/dark switch and a new text typeface (Carlito).
- **2026-12-22 (DATA v223, Zahn master v19, Zahn texts v20):** The owner has played 100 Zahn openings from the scans: 5 were right, 31 were completed and 64 corrected; the tune pages and the melody search use the checked notes. The first-line register of Schrader's Tondern hymnal of 1731 (1,158 lines) is indexed (`data/sources/schrader_1731_register.csv`): 797 lines are tied to a German text here by their first words, with a link to the page. That gave 18 Danish and Norwegian hymns, most of them Brorson's, the German original they lacked, nine of them new to this collection.
- **2026-12-22 (DATA v222):** Johann Hermann Schrader's *Vollständiges Gesang-Buch* (Tondern 1731), the German hymnal Brorson worked from, is on archive.org; 12 of its hymns link to their page from the German text and from the Danish and Norwegian translations. The original of Brorson's *Jesus han er syndres ven* is now Schrader's no. 286, *Jesus nimmt die Sünder an, ach! ein Wort voll Kraft und Leben* (added), not the later hymn with the same opening.
- **2026-12-22 (DATA v219–v221):** many more tune pages now link to a four-voice setting in a public-domain chorale book: Tucher's *Schatz des evangelischen Kirchengesangs* (1848), Layriz's *Kern des deutschen Kirchengesangs* (2nd ed., 1849–55, vols. I–III), the *Eisenach* melody book of 1854 (edited by Tucher, Faißt and Zahn himself) and Lindeman's *Melodier til Landstads Salmebog* (1875), all scanned by the Bavarian State Library. Each book has its own table in `data/sources/` with every melody, its page and the source the book names. A melody is tied to a Zahn tune by first line and named source, with the opening notes read where there was doubt; every tie is marked *probable*. Two Danish hymns linked to their German original.
- **2026-12-16, towards release 1.0:** the Nordic tune index (623 melodies of the Nordic traditions not in Zahn, `data/core/nordic_tunes.csv`, with the Nordic names of Zahn melodies in `nordic_names_for_zahn_tunes.csv`) and Zahn's list of sources (vol. 6, 1,585 books and manuscripts, `zahn_sources.csv`) are now in the data and on the site, each with its own pages, with links to digitized copies of 21 of the most-cited source books (`zahn_source_scans.csv`) and, where Zahn's leaf or page can be found in a copy, to the very page of each tune (`zahn_tune_source_pages.csv`); texts that are originals are marked as such; an Open questions page gathers every link still marked *probable* or *check*. New tools on the site: a tune number converter (a melody's number in each chorale book and hymnal indexed here, BWV and Zahn), a never-translated finder, a meter-fit mark (translations in the original's meter), a table of the tunes each language sings a hymn to, and a data feed with one JSON file per record (`api/` on the website). See *Scope* below.
- **2026-12-16 (DATA v214–v215):** the 1697 *Koralpsalmboken* (melody printed with each hymn) is now a source of settings links: 29 Zahn tunes link to the page where it prints them (probable, tied through the German original of the Swedish hymn). The Landstad–Blix hymnal [1893] turned out to print words only, so it is not one. Two more Swedish hymns linked to their German original (one German text added from Fischer).
- **2026-12-16 (DATA v212–v213):** 51 more Polish hymns of Heczko's *Kancjonał* linked to their German original (6 marked *check*); four German originals added from Fischer's *Kirchenlieder-Lexicon* (Sturm, Zesen, Münter, Diterich).
- **2026-12-16 (DATA v210–v211):** 25 more Greenlandic hymns (*Tuksiautit*); 383 hymns of the Swedish hymnal of 1695 link to their page, with melody, in the 1697 *Koralpsalmboken* (archive.org), found through its register.
- **2026-12-16 (DATA v208–v209):** 8 more Polish hymns of Heczko's *Kancjonał* name their German original; 44 more hymns of the Greenlandic *Tuksiautit* (1818) added from a third reading of the scan (8 linked to a German text). All *probable*.
- **2026-12-16 (DATA v207):** 30 more melodies in Kingo's *Graduale* (1699) linked from their tunes' pages (47 in all), from the book's register read on the page images.
- **2026-12-16 (DATA v206):** page links for 100 hymns in Andreas Hauge's *Psalmebog til Kirke- og Huus-Andagt* (Skien 1863, HathiTrust).
- **2026-12-16 (DATA v205):** HathiTrust page links for the Swedish hymnal of 1819 (Rock Island 1885 printing; 130 rows) and Landstad's *Kirkesalmebog* (Bergen 1899 copy; 183 rows, incl. the 1869 numbers).
- **2026-12-16 (DATA v204):** links from 2,580 rows to the hymn's page in a public-domain scan or text: the Finnish hymnals of 1886 and 1701 (each hymn's text on koraali.fi), the Icelandic *Sálmabók* (1899 printing, HathiTrust), Heczko's Polish *Kancjonał* and the Greenlandic *Tuksiautit* (1818), and Landstad's *Kirkesalmebog* with Blix's *Nokre Salmar* ([1893], with three-part settings), the last three uploaded by the compiler to archive.org. `data/sources/songbook_links.csv` now also lists scans found on HathiTrust for the Swedish hymnal of 1819, the Norwegian Synod's hymnal (1903),.
- **2026-12-15 (DATA v203):** 12 more of the hymns the *Sálmabók* of 1886 marks as translated now name their original (5 German, 5 Danish, 2 English, e.g. *Lobe den Herren*, *Wenn mein Stündlein vorhanden ist*, *Abide with me*), each marked *probable*.
- **2026-12-15 (DATA v202):** the Icelandic *Sálmabók* of 1886 (1899 printing): 171 hymns already in the data now show this book among their hymnals, and 466 more Icelandic texts were added from its first-line index — 266 Icelandic originals and 200 hymns the book marks as translated (20 with the German or Danish original named; the rest still to identify).
- **2026-12-14 (DATA v196–v201):** texts of German origin in three more languages, from books shared by a reader: Polish (PL-) from Heczko's *Kancjonał* (Cieszyn, 16th ed. [1914?]), taking only the hymns the book itself marks as translated from German; Lithuanian (LT-) from Bretkūnas's *Giesmes Duchaunas* (1589), the hymns translated from the German *Geistliche Lieder* and those reprinted from Mažvydas that follow a German hymn; and Greenlandic (KL-) from the Moravian hymnal *Tuksiautit* (Gnadau 1818), which prints the German hymn or stanza each hymn renders. German originals named from the books' own marks are *probable*; the Greenlandic headings were read by OCR, and about 85 hymns are still to add.
- **2026-12-14 (DATA v195):** tune pages now also link to the page that prints the tune in Berggreen's four-voice *Melodier* (1st ed., 1853), Bielefeldt's *Melodier til Psalmebog for Kirke og Hjem* (1900), Haeffner's *Svensk Choralbok* (1820) and Kingo's *Gradual* (1699), all public-domain scans on archive.org. Melody-by-melody page indexes of the first three books (`data/sources/bielefeldt_1900_melodies.csv`, `haeffner_1820_melodies.csv`, and the Berggreen columns of `berggreen_origins.csv`) and 17 melodies of the Gradual (`kingo_graduale_1699_melodies.csv`); a melody is tied to a Zahn tune only by name through data we already held, or where its opening was read, and every such tie is marked *probable*.
- **2026-12-14 (DATA v194):** links to the page in a public-domain scan for 1,211 rows of six Danish and Norwegian books: Pontoppidan 1740, Breitendich 1764, Guldberg 1779, Belsheim 1876, Foltmar 1785 and Kingo's hymnal (column 'Scan page (link, 2026-12-14)'). The scans are on archive.org, nb.no and Google Books, and each page rule was checked on the page images. `data/sources/songbook_links.csv` lists the 78 hymnals and chorale books our tables cite: full title, public-domain status, scan, how its page links work, and whether it can be a source of settings (only public-domain books that print music). Tune pages now link to the page of Breitendich (1764) or Foltmar (1785) that prints the tune.
- **2026-12-14 (DATA v191–v193):** Den Danske Salmebog (1953) matched to 721 Danish rows (credit line and melody heading); 36 duplicate Danish rows merged; 259 rows dated earlier from its credits.
- **2026-12-08 to 12-12 (DATA v99–v190, Zahn texts v18):** Danish, Norwegian and Swedish texts grew from 1,106 to 3,025 rows (Swedish hymnals of 1695 and 1819, the Danish Reformation hymnals, Norwegian-American and Danish-American hymnals), and other-language texts from 475 to 1,783 (Finnish hymnals of 1701 and 1886, Icelandic). Every text now has its earliest known year, with what kind of year it is and its source. German texts were checked against Fischer's Kirchenlieder-Lexicon, Fischer–Tümpel, Wackernagel, Koch and König (1738).
- **2026-12-12, charts:** a new Charts page (how hymns moved between languages, who translated whom, translation coverage by German author, a map of where the tunes were first printed, the meter landscape, which hymnals share which hymns, the most printed hymns); a "Life in print" chart on tune pages, and "In the hymnals, over time" and "A hymn's journey" on hymn pages. Drawn in the browser from the site data and `site-data/viz.json` (`build/viz/viz_data.py`); D3 and the map outlines are in `assets/vendor/`.
- **2026-12-04 (DATA v98):** accents restored on 234 Czech first lines, which came from hymnary.org without diacritics; 21 lines that were misread in that source are marked for checking against the print.
- **2026-12-01 (DATA v97, Zahn master v17, Zahn texts v13):** 3 cut-off first lines of Matthew Carver's translations completed; 2 titles from Julian marked as duplicates; a German line taken out of the English list; headings for 16 Zahn tunes as Zahn prints them; notes in brackets moved out of 191 first lines (Zahn's *weltl.* is now a secular-song mark).
- **2026-12-01, links out:** `data/core/outside_links.csv` (2,646 links from 320 people, 221 texts and 4 tunes to Wikidata, Wikipedia, IMSLP, CPDL, hymnary.org, Deutsche Biographie and Bach digital); `data/core/cpdl_settings.csv` (1,911 choral settings and 149 text pages on the Choral Public Domain Library, for 762 texts); `data/core/bach_settings.csv` (J. S. Bach's settings of 292 Zahn tunes, from bach-chorales.com); a Wikidata column in `persons.csv`.
- **2026-11-23:** `data/core/persons.csv` (377 authors, translators and composers with dates and GND/VIAF IDs) and `data/core/text_guidance.csv` (place in the family tree, own or borrowed tune, copyright guidance); German and Danish first lines spell- and OCR-checked.

Every version of the working database is listed in `CHANGELOG.md`.

"""
qc = """## How it was checked
- **QC #2** (2026-11-14 to 11-19): seeded random samples in 16 batches, one per way the data were made. A batch passed at no more than 1 serious error in 60 or more rows; every error found was fixed and looked for wherever else it could occur.
- **QC #3** (2026-11-20): an automated check of every row, a full read of the latest changes, and a 500-row random sample with 1 serious error, so the serious-error rate is at most about 1 % at 95 % confidence. That error and 25 mislabelled rows found by the sweep were fixed.
- **Last additions** (DATA v89): Finnish melodies re-read from the hymnal's printed music and Czech links checked against the Evangelický zpěvník 2021; 2 serious errors found and fixed in DATA v90.
- **Since 2026-12-08** (DATA v99–v215): each batch of additions was checked when it was made, against the source and by a script that looks for links to missing or duplicate texts; matches marked *check* were read again, and the compiler decided the open questions. See `CHANGELOG.md`.

"""
i = s.index('## What this is')
if '**Since 2026-12-08**' not in s:
    s = s.replace("fixed in DATA v90.\n\n## Method", "fixed in DATA v90.\n- **Since 2026-12-08** (DATA v99–v215): each batch of additions was checked when it was made, against the source and by a script that looks for links to missing or duplicate texts; matches marked *check* were read again, and the compiler decided the open questions. See `CHANGELOG.md`.\n\n## Method", 1)
s = head + s[i:]
if '## How it was checked' not in s:
    s = s.replace('## Method', qc + '## Method', 1)
s = re.sub(r'release 0\.9 \(provisional, \d{4}-\d{2}-\d{2}\)', f'release 0.9 (provisional, {DATE})', s)
# counts and file table from the CSVs (2026-12-14)
import csv, json, collections
def rows(n):
    with open(f'{R}/data/core/{n}', encoding='utf-8-sig') as g: return list(csv.DictReader(g))
nd = rows('de_texts_added.csv'); sc = rows('scandinavian_texts.csv'); ol = rows('other_language_texts.csv')
c = collections.Counter(r['Text ID'][:2] for r in sc); o = collections.Counter(r['Text ID'][:2] for r in ol)
fmt = lambda n: f'{n:,}'
ndup = sum('DUPLICATE' in r['Status'] for r in nd); last = max(r['Text ID'] for r in nd)
s = re.sub(r'and [\d,]+ added by this project \(DE-05898…DE-\d+; \d+ of them', f'and {fmt(len(nd))} added by this project (DE-05898…{last}; {ndup} of them', s)
if os.path.exists(f'{R}/data/core/zahn_source_scans.csv'):
    _ns = len({r['Zahn source no.'] for r in rows('zahn_source_scans.csv')})
    s = re.sub(r'digitized copies of \d+ of the most-cited', f'digitized copies of {_ns} of the most-cited', s)
# v19 (2026-12-17): names zahn_tune_source_pages.csv. v18 (2026-12-16): the tune count leaves out the master rows marked 'Duplicate of row' (79 extraction overlaps)
_zt = rows('zahn_tunes.csv'); _nd = sum(1 for r in _zt if (r.get('Duplicate of row') or '').strip())
s = re.sub(r'- \*\*[\d,]+ tunes\*\* — every melody in Johannes Zahn, \*Die Melodien der deutschen evangelischen Kirchenlieder\* \(6 vols\., 1889–1893\), with its Zahn number, source, meter and opening notes, and a link to the scan of the tune\.(?: \([^)]*duplicate[^)]*\))?',
           lambda _: f"- **{fmt(len(_zt) - _nd)} tunes** — every melody in Johannes Zahn, *Die Melodien der deutschen evangelischen Kirchenlieder* (6 vols., 1889–1893), with its Zahn number, source, meter and opening notes, and a link to the scan of the tune. ({fmt(len(_zt))} rows in `zahn_tunes.csv`: {_nd} are marked as duplicate extractions of another row, in the column *Duplicate of row*.)", s)
s = re.sub(r'\(([\d,]+) English–tune links\)', f"({fmt(len(rows('en_tune_links.csv')))} English–tune links)", s)
s = re.sub(r'- \*\*[\d,]+ Danish, Norwegian and Swedish texts\*\*, linked to their German originals and to Zahn tunes \([\d,]+ links\)',
           f"- **{fmt(len(sc))} Danish, Norwegian and Swedish texts** (Danish {fmt(c['DA'])}, Swedish {fmt(c['SV'])}, Norwegian {fmt(c['NO'])}), linked to their German originals and to Zahn tunes ({fmt(len(rows('scandinavian_tune_links.csv')))} links; more tunes in the column 'Nordic tune(s)')", s)
s = re.sub(r'- \*\*[\d,]+ Finnish, Czech, Slovak, Polish and Spanish texts\*\*:[^\n]*',
           f"- **{fmt(len(ol))} Finnish, Icelandic, Czech, Slovak and other texts**: Finnish (FI-, {fmt(o['FI'])}: the hymnals of 1701, 1886 and 1986), Icelandic (IS-, {o['IS']}), biblical-Czech translations of the Tranoscius tradition from the Cithara Sanctorum (CS-, {o['CS']}) and their modern Slovak forms from the Evanjelický spevník (SK-, {o['SK']}), Polish (PL-, {o['PL']}), Lithuanian (LT-, {o['LT']}) and Greenlandic (KL-, {o['KL']}) texts of German origin, and a few Spanish (ES-, {o['ES']}) and Faroese (FO-, {o['FO']}) texts.", s)
M = json.load(open(f'{R}/manifest.json'))
tab = '| File | Rows | From sheet |\n|---|---|---|\n' + ''.join(f"| `{m['file']}` | {fmt(m['rows'])} | {m['sheet']} |\n" for m in M)
s = re.sub(r'\| File \| Rows \| From sheet \|\n\|---\|---\|---\|\n(?:\|[^\n]*\n)+', lambda _: tab, s, 1)
s = s.replace("(DE-, DA-, NO-, SV-, FI-, CS-", "(DE-, DA-, NO-, SV-, FI-, CS-")
s = s.replace("FI- (Finnish), CS- (Czech", "FI- (Finnish), IS- (Icelandic), FO- (Faroese), LT- (Lithuanian), KL- (Greenlandic), CS- (Czech")
s = s.replace("IS- (Icelandic), FO- (Faroese), CS- (Czech", "IS- (Icelandic), FO- (Faroese), LT- (Lithuanian), KL- (Greenlandic), CS- (Czech")
s = s.replace("LT- (Lithuanian), KL- (Greenlandic), LT- (Lithuanian), KL- (Greenlandic), ", "LT- (Lithuanian), KL- (Greenlandic), ")
# Scope section (2026-12-16, release 1.0 work): the 1900 cut-off and the originals counted from the CSVs
cnt = collections.defaultdict(collections.Counter)
for n in ('scandinavian_texts.csv', 'other_language_texts.csv'):
    for r in rows(n):
        mm = re.match(r'(\w+) original', r.get('Relation', '') or '')
        if not mm: continue
        y = re.search(r'\d{4}', r.get('Year (2026-12-09)', '') or '')
        if y: k = 'to1900' if int(y.group()) <= 1900 else 'after'
        else: k = 'to1900' if re.search(r'18[0-9]{2}|1[5-7][0-9]{2}', r.get('Hymnals', '') or '') else 'undated'
        cnt[mm.group(1)][k] += 1
nt = len(rows('nordic_tunes.csv')) if __import__('os').path.exists(f'{R}/data/core/nordic_tunes.csv') else 0
tab2 = '| Language of the original | Up to 1900 | After 1900 | No date |\n|---|---|---|---|\n' + ''.join(
    f"| {k} | {fmt(v['to1900'])} | {fmt(v['after'])} | {fmt(v['undated'])} |\n" for k, v in sorted(cnt.items(), key=lambda kv: -sum(kv[1].values())))
scope = (f"## Scope\n\nRelease 1.0 aims to cover **Lutheran hymns written up to 1900**, with the same cut-off for every language: the German hymns with Zahn's melodies, "
         f"their translations, and the hymns first written in Danish, Norwegian, Swedish, Finnish, Icelandic and the other languages of the Lutheran north and east. "
         f"A few later texts stay where a hymnal of the period prints them or they carry an older tune; folk melodies come in only with a trustworthy source. "
         f"Beside Zahn's melodies stands the Nordic tune index ({fmt(nt)} melodies of the Nordic traditions that are not in Zahn, `data/core/nordic_tunes.csv`).\n\n"
         f"Originals first written in a Nordic or other non-German language (rows whose relation is '… original', including those marked only probable), by the year the data give for the text "
         f"(a text with no year but found in a hymnal printed before 1900 counts as up to 1900):\n\n" + tab2 +
         "\nGerman originals are Zahn's register and the German texts added by this project. On the website, texts at the top of their family are marked *original*; "
         "the open links are gathered on its Open questions page.\n\n")
s = re.sub(r'## Scope\n\n.*?(?=## What this is)', '', s, flags=re.S)
s = s.replace('## What this is', scope + '## What this is', 1)
s = re.sub(r'\(DATA v99–v\d+\): each batch', f'(DATA v99–v{DV}): each batch', s)   # v20
open(f, 'w', encoding='utf-8').write(s)
print('README top rewritten')
