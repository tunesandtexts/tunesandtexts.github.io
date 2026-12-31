# Data dictionary — Tunes and Texts: Lutheran Hymns in German, Scandinavian and English, release 1.1

Generated from the CSV files of release 1.1 with later additions (DATA v299, Zahn tune master v39, Zahn texts and links v34; columns trimmed per SOURCE_AUDIT.csv are not listed). One section per CSV file: every column, how many rows have a value, an example, and what it means. Columns ending in **URL** hold the link that the spreadsheet cell to their left carried (Zahn scan, hymnary.org page, Julian page, source scan).

**IDs:** tunes = Zahn no. (with a/b/c variant); texts = DE-/DA-/NO-/SV-/FI-/CS-/SK-/PL-/ES- + number (DE-00001–05897 from Zahn's register, higher DE numbers added by this project); English = EN-xxxxx; sources = vol. VI bibliography numbers.
**Status words:** confirmed (checked against the source or two agreeing sources) / probable / check (needs a look) / structural (implied by another link).
**Evidence tags in 'DE link basis' (Julian rows, DATA v24 on):** PR printed page (certain) · SC Julian's scanned text, IMSLP copy (probable) · JV Julian 1907 scanned text, archive.org (probable) · KN Claude's judgement only (probable).
**Anonymisation:** the project owner's review columns are headed "Owner's review …"; notes say "owner".
**REJECTED links** are kept, never deleted: Status 'REJECTED (who, date: why) | was: …'. **DUPLICATE** German texts are kept and name the text that replaces them.

## Core tables (the database proper)

### en_texts.csv (7,631 rows)

From: Tunes_and_Texts_DATA_2026-12-31_v299.xlsx, sheet 'EN Texts'.

| Column | Filled | Example | Meaning |
|---|---|---|---|
| EN ID | 7,631 | EN-00001 | Project ID of an English text: one per distinct first line per translator. |
| English first line | 7,631 | All Glory Be to God on High | English first line. |
| hymnary | 7,631 | ▶ hymnary text | Link to the text on hymnary.org (or a hymnary search on the first line). |
| hymnary URL | 7,631 | https://hymnary.org/text/all_glory_be_to_god_on_high_and_tha | Link carried by 'hymnary' (as a URL). |
| Translated from (DE ID) | 6,481 | DE-00295 | The German (or Danish…) text this translates. |
| DE link basis | 7,610 | exact; confirmed by hymnary German-title search 2026-11-08 | How the German link was made, and how sure it is (e.g. "probable"). |
| German first line (KGB 1862) | 601 | Allein Gott in der höh' sei ehr | German first line in the spelling of the Kirchen-Gesangbuch 1862 index. |
| KGB no. | 601 | 1 | Number in the Kirchen-Gesangbuch 1862. |
| Authors (hymnary) | 2,893 | Catherine Winkworth; Nikolaus Decius / Gilbert E. Doan, 1930 | Author/translator credits as hymnary.org gives them. |
| Tune names (hymnals) | 1,199 | ALLEIN GOTT IN DER HOEH SEI EHR / ALLEIN GOTT IN DER HÖH / A | Tune names this text is printed with in our hymnal exports. |
| Zahn tune(s) as printed in hymnals | 414 | 4457 | Zahn numbers of those tunes. |
| View tune: Zahn tune(s) as printed in hymnals | 414 | ▶ 4457 (III, p. 80) | Link to the Zahn scan of the first of those tunes. |
| View tune: Zahn tune(s) as printed in hymnals URL | 414 | https://archive.org/details/1508285990bsb11304501/page/80/mo | Link carried by 'View tune: Zahn tune(s) as printed in hymnals' (as a URL). |
| Translation group (candidate) | 138 | EN-00007 | EN ID of the text this one is probably a version of (same translation, altered). |
| Hymnals | 5,407 | CW'21 935, CW'93 263, ELH 35, ELHB 261, HFCH1928 2, HOoS1901 | Hymnals (hymnary codes) or source posts the text appears in. |
| hymnary text ID | 3,188 | all_glory_be_to_god_on_high_and_thanks_f all_glory_be_to_god | hymnary.org textAuthNumber (URL: hymnary.org/text/<id>). |
| Origin | 7,631 | KGB 1862 comparison index | Where this English text entered our list (hymnary German list, Carver, Julian, KGB index …). |
| Spelling variants | 151 | All Glory Be to God on High / All glory be to God on high | Other spellings/forms of the first line seen in sources. |
| Match key (EN) | 7,630 | all glory be to god on high | Normalized first line used for matching. |
| German first line (Carver post title) | 2,003 | Kommt her und schaut, kommt | For Carver's translations: the title of his post (the German first line). |
| Translator | 3,757 | Catherine Winkworth | Translator. |
| hymnary: original language German | 3,012 | yes | yes = hymnary marks the text's original language as German. |
| Julian | 2,852 | p. 425 ii: in C. U. (Dalston Hospital H. Bh, 1848) | Julian, Dictionary of Hymnology (1907): page and note where the translation is listed. |
| Julian URL | 43 | https://archive.org/details/dictionaryofhymn02lond/page/1287 | Link carried by 'Julian' (as a URL). |
| Candidates | 66 | DE-05905; DE-05909 (KGB 53 / 78 — moved here 2026-11-13: no  | Possible German originals (ID: first line (score)) when the link is not settled. |
| ELH Handbook | 255 | ELH 35: original German "Allein Gott in der Höh’ sei Ehr’" | Note from the Evangelical Lutheran Hymnary Handbook. |
| First-line note (moved out of the first line, 2026-11-08) | 214 | x2 | Notes that had been part of the first line (e.g. "x2"), or notes on how a row was added. |
| hymnary German-title search (2026-11-08) | 662 | confirmed by hymnary search: Allein Gott in der Höh sei Ehr | Result of searching hymnary for the German title. |
| Meter (normalized) | 4,516 | 8.7.8.7.8.8.7 | Syllables per line, dot-separated; L.M./C.M./S.M. and D written out. |
| Meter source | 4,517 | hymnary | Where the meter came from (register, tunes, hymnary, inherited). |
| Free Lutheran Chorale-Book (Neuendorf, 2026-11-10) | 71 | Sts. 4–8, 9b, Christopher J. Neuendorf, 2018 (sts. 1–3, 9a T | Neuendorf credit + URL when an EN text has the same first line as one of his (often a different or older translation) |
| Hymnoglypt post (Carver) | 2,003 | https://matthaeusglyptes.blogspot.com/2008/10/kommt-her-und- | URL of Matthew Carver's Hymnoglypt blog post with this translation (added DATA v42). |
| Hymnoglypt post (Carver) URL | 2,003 | https://matthaeusglyptes.blogspot.com/2008/10/kommt-her-und- | Link carried by 'Hymnoglypt post (Carver)' (as a URL). |
| Hymnoglypt link basis (2026-11-13) | 2,003 | title | How the post was matched: by title, or by title + English first line found in the post. Where Carver revised a translation, the row listing both dates links to the later post; duplicate rows (see 'Duplicate of (EN ID)') link to the post dated as in their own 'Hymnals' cell (DATA v43). |
| Duplicate of (EN ID) | 55 | EN-00003 | Set on the later of two rows holding the same Carver translation (same post, same first line; entered twice by the 2026-11-11 gap-fill): the EN ID of the earlier row. Nothing deleted (DATA v43). |
| First line before QC (2026-11-13) | 40 | O heilige Dreifaltigkeit | The first line as it stood before the QC fix of 2026-11-13 (filled only where 'First line' / 'English first line' was repaired). |
| First-line QC (2026-11-13) | 97 | NOT A TEXT — import artifact (QC 2026-11-13, owner's answer) | QC note on the first line (2026-11-13): how it was repaired and how sure (certain / probable), or a flag — NOT A FIRST LINE / NOT AN ENGLISH (GERMAN) LINE / TITLE / check. Rows flagged NOT … are kept, not deleted; leave them out of first-line searches. |
| Translator (standard) | 4,394 | Catherine Winkworth | Translator in one standard form (full name where the source makes it clear, e.g. 'Miss Winkworth' → Catherine Winkworth; 'alt.', dates and OCR slips removed); blank where the printed value is unreadable or not a translator. 'Translator' keeps the value as printed. |
| Translator standard basis (QC 2026-11-13) | 4,420 | as printed | How 'Translator (standard)' was made: as printed / standardised (name form, title, OCR, 'alt.') / incomplete name — as printed / anonymous — book named / unreadable — left blank. |
| German link before re-check (2026-11-13) | 336 | DE-04369 / exact / German author (hymnary): possible: author | The German link and its basis before the QC re-check of 2026-11-13 (filled only on the 337 rows whose link had rested on an author guess: 'possible: …'). |
| German link re-check (QC 2026-11-13) | 356 | confirmed — confirmed: hymnary.org German Title "O Lamm Gott | Outcome of the re-check: confirmed (hymnary.org German Title), kept (probable — Claude by meaning), relinked old → new, or link removed (old ID moved to Candidates), with the basis. |
| QC2 round 1 (2026-11-14) | 11 | relinked — KGB 1862 line is Luther's 'Dies sind die heil'gen | Note from that quality-control round (what was checked or changed). |
| QC2 round 2 (2026-11-14) | 493 | relinked DE-00804 → DE-00805 (certain); hymnary credits M. C | Note from that quality-control round (what was checked or changed). |
| Copyright (hymnary, 2026-11-14) | 3,186 | © 2006 Concordia Publishing House // Tr. © 1978 Lutheran Boo | Copyright note hymnary.org gives for the text. |
| QC2 round 3 (2026-11-14) | 560 | linked to DE-05664 (probable) | Note from that quality-control round (what was checked or changed). |
| QC2 round 4 (2026-11-15) | 98 | owner 2026-11-16: 3498a, later altered form (English hymnals | Note from that quality-control round (what was checked or changed). |
| QC2 round 5 (2026-11-16) | 25 | owner 2026-11-16: Borthwick's "How blessed from the bonds of | Note from that quality-control round (what was checked or changed). |
| QC2 round 6 (2026-11-16) | 53 | KGB 1862 no. 135 and hymnary (H. Held) — Zahn DE-03275 "Komm | Note from that quality-control round (what was checked or changed). |
| QC2 round 7 (2026-11-19) | 97 | Carver's post: "Allmächtiger ewiger Gott, der du die Welt re | Note from that quality-control round (what was checked or changed). |
| Original language (QC2 r7, owner 2026-11-19) | 69 | Latin original — Zahn lists the Latin text DE-04973 "Te deum | Original language when it is not German (e.g. Latin), as decided in QC #2 round 7. |
| QC2 round 8 (2026-11-19) | 3 | Carver's post: "Gelobet sei der Herre" (L. Helmbold), 12-lin | Note from that quality-control round (what was checked or changed). |
| First line before spell check (2026-11-20) | 244 | Now our worship weet is o'er | The English first line as it stood before the spell check of 2026-11-20 (DATA v91–v92; filled only where the first line was corrected: OCR errors, typos, soft hyphens, words in capitals). |
| Owner review (2026-12-01) | 98 | Original: 'Castillo fuerte es nuestro Dios'. Was: A mighty f | What the owner's reviews of 2026-12-01 changed on this row (short-title check; notes in brackets moved out of the first line, e.g. Zahn's 'weltl.' = secular song), and the line as it was. |
| Year (2026-12-09) | 7,462 | 1848 | Earliest known year of the text (2026-12-09 dating pass; later passes v186–v190 filled the last gaps). |
| Year kind (2026-12-09) | 7,462 | first published | What that year is: printed in (a dated book), written, author's death year (latest possible), mentioned in (a source), printed by, etc. |
| Year source (2026-12-09) | 7,462 | Julian, Dictionary of Hymnology (1907): year of the translat | The book, register or page the year comes from. |
| Translator in full (2026-12-28) | 837 | Louis Heyl | The translator (or writer) with the name written out, where the source prints a shortened one. |
| Translator in full: basis (2026-12-28) | 837 | hymnary.org, the same hymn | Where the full name comes from: hymnary.org, the printed abbreviation written out, or (marked probable) general knowledge. |

### en_tune_links.csv (4,214 rows)

From: Tunes_and_Texts_DATA_2026-12-31_v299.xlsx, sheet 'EN-Tune links'.

| Column | Filled | Example | Meaning |
|---|---|---|---|
| EN ID | 4,214 | EN-00001 | Project ID of an English text: one per distinct first line per translator. |
| hymnary | 4,111 | ▶ hymnary text | Link to the text on hymnary.org (or a hymnary search on the first line). |
| hymnary URL | 4,111 | https://hymnary.org/text/all_glory_be_to_god_on_high_and_tha | Link carried by 'hymnary' (as a URL). |
| Zahn no. | 4,214 | 4457 | Zahn melody number as used for joins (variants may be written 25.1; see Zahn no._Original). |
| View tune: Zahn no. | 4,177 | ▶ 4457 (III, p. 80) | Link to the Zahn scan (archive.org) at the tune's page; "+n" = more numbers in the cell. |
| View tune: Zahn no. URL | 4,177 | https://archive.org/details/1508285990bsb11304501/page/80/mo | Link carried by 'View tune: Zahn no.' (as a URL). |
| Relation | 4,214 | Zahn: melody listed under the source text | Kind of link (printed with this tune in a hymnal / melody listed under the source text / named as Mel. …). |
| Via DE ID | 3,540 | DE-00295 | German text through which the tune link was inherited. |
| Source | 4,214 | Zahn register via Texts sheet | Where the row comes from. |
| Hymnal | 90 | CBfE1863 | Hymnal code (hymnary) or book. |
| Number | 90 | 1 | Number in that hymnal. |
| Tune name | 156 | Allein Gott in der Höh' sei Ehr' | Tune name as printed. |
| Variant family (chosen by incipit) | 45 | 624 | The variant (a/b/c) of the Zahn melody whose opening matches the printed tune. |
| View tune: Variant family (chosen by incipit) | 45 | ▶ 624 (I, p. 172) | Link to that variant's scan. |
| View tune: Variant family (chosen by incipit) URL | 45 | https://archive.org/details/1508283124bsb11304498/page/172/m | Link carried by 'View tune: Variant family (chosen by incipit)' (as a URL). |

### scandinavian_texts.csv (3,206 rows)

From: Tunes_and_Texts_DATA_2026-12-31_v299.xlsx, sheet 'Scandinavian texts'.

| Column | Filled | Example | Meaning |
|---|---|---|---|
| Text ID | 3,206 | DA-0001 | Project text ID: DE-xxxxx German, DA-/NO-/SV-xxxx Scandinavian. |
| Language | 3,206 | Danish | Danish / Norwegian (Bokmål, Nynorsk) / Swedish. |
| First line | 3,206 | Ak, himmelsøde Ord | First line as printed. |
| Danish first line (GGG, modern spelling) | 111 | Bort, verden, af mit sind og øje | Danish first line from Gesangbuch-GGG lists, modern spelling. |
| Owner's decision | 0 |  | The owner's decision on this row in the 2026-11-10 review (sheet column was 'Your decision'). |
| Translated from | 1,231 | DE-07979 | DE ID of the German original. |
| Relation | 3,196 | translation of German | Kind of link (printed with this tune in a hymnal / melody listed under the source text / named as Mel. …). |
| Translator(s) | 1,310 | H. A. Brorson | Translator(s). |
| Nynorsk version of | 14 | NO-0001 | Text ID of the Bokmål/Danish text this Nynorsk text renders. |
| German author(s) | 698 | L. Laurenti | Author of the German original. |
| Link status | 3,206 | confirmed: Brorson, Troens rare Klenodie, ed. L. J. Koch (19 | How sure the link to the German original is, and how it was made (older status kept after "was:"). |
| Candidates | 506 | DE-05206: Wach auf, mein Herz, die Nacht (0.33) / DE-03979:  | Possible German originals (ID: first line (score)) when the link is not settled. |
| Credits (hymnary) | 508 | SLKA1919: Lau. Laurenti; Brorson | Credits as hymnary gives them. |
| Hymnals | 3,016 | PSNE1890 302, SLKA1919 636; Guldberg 1778 no. 127; Pontoppid | Hymnals (hymnary codes) or source posts the text appears in. |
| Tune(s) | 1,061 | O! Gud, du fromme Gud! | Tunes named for this text in our sources. |
| Spelling variants | 347 | Ach! himmel-søde ord af Jesu læber flyde | Other spellings/forms of the first line seen in sources. |
| Old ID(s) | 352 | NO-0003 | Earlier IDs of this text (see ID changes sheets). |
| Note | 2,989 | printed unrevised in Norwegian books; NO-0003 retired → DA-0 | Notes. |
| Attribution (HM register, as printed) | 229 | Nikolaus Herman 1560 ; Hans Thomissøn 1569 | Attribution printed in the HM 2004 register. |
| Source | 2,738 | Pontoppidan 1740 no. 190, p. 199 (project data) | Where the row comes from. |
| Den Danske Salmebog 2002 | 590 | no. 508: Bryd frem, mit hjertes trang at lindre | Number and first line in Den Danske Salmebog 2002. |
| First line printed in | 1,931 | Norwegian book | Which book the first line is taken from. |
| Match key (DA/NO spelling-normalized) | 2,208 | ak himelsøde ord | Normalized first line used for matching. |
| Meter (normalized) | 227 | 7.6.7.6.7.6.7.6 | Syllables per line, dot-separated; L.M./C.M./S.M. and D written out. |
| Meter source | 227 | Norsk salmebok 2013 meter register (Norwegian form, N13 338) | Where the meter came from (register, tunes, hymnary, inherited). |
| N13 no. (Norsk salmebok 2013) | 173 | 338 | Number in Norsk salmebok 2013. |
| N13 meter code (Haavik) | 56 | 8.26 8.0-j-7.6.7.6.7.6.7.6 | Haavik's meter code for N13. |
| N13 register (KM 2012): author / translator / melody | 89 | Gerhardt, Paul / tr. Brorson, Hans Adolph / mel. Teschner, M | N13 register entry. |
| Belsheim 1876: German original (probable) | 39 | DE-01371 (new) | Belsheim's (1876) German original, probable; existing links not changed. |
| Owner's review 2026-11-10 | 45 | yes — accepted: DE-00828: Dein Heil, o Christ, nicht zu vers | The owner's decision on this row in the 2026-11-10 review. |
| Pontoppidan 1740 review: German original (2026-11-10) | 563 | — Danish original (no German source) — probable; owner: assu | The German original found in the 1740 review (ID, first line, confidence, basis, hymn no.) — shown even where our own 'Translated from' differs; never used to overwrite it. |
| Owner's review 2026-11-12 | 19 | Q8: Danish original by P. J. Vinstrup (hymnary.org) — not 'H | The owner's decisions from 2026-11-12 on (decision pages), or a change made on the owner's instructions; dated entries separated by ' | '. |
| First line before QC (2026-11-13) | 25 | O Gud | The first line as it stood before the QC fix of 2026-11-13 (filled only where 'First line' / 'English first line' was repaired). |
| First-line QC (2026-11-13) | 27 | completed from the owner's 1740 transcription (stanza 1, fir | QC note on the first line (2026-11-13): how it was repaired and how sure (certain / probable), or a flag — NOT A FIRST LINE / NOT AN ENGLISH (GERMAN) LINE / TITLE / check. Rows flagged NOT … are kept, not deleted; leave them out of first-line searches. |
| Same text as (QC 2026-11-13) | 104 | DA-0274 | The other ID under which the same Danish/Norwegian text is entered (Norwegian-book form and Den Danske Salmebog 2002 form of one translation), checked by Claude 2026-11-13; both rows point to each other. |
| Troens rare Klenodie 1894 (QC 2026-11-13) | 139 | confident: TrK no. 100, p. 132 (Troens rare Klenodie) — http | Where the text is in Troens rare Klenodie (1894 ed.), and what that check found. |
| Author/translator (from Troens rare Klenodie) | 76 | Brorson (TrK no. 100, p. 132) — Troens rare Klenodie is Bror | Author/translator credit taken from Troens rare Klenodie. |
| QC2 round 1 (2026-11-14) | 3 | German link DE-00882 removed (wrong author guess) | Note from that quality-control round (what was checked or changed). |
| First line before spell check (2026-11-23) | 61 | Dit Navn, o Jesu, loker mig | — |
| Owner review (2026-12-01) | 3 | Scanning junk '(lOstr)' removed. Was: Christ laa y dødzens b | What the owner's reviews of 2026-12-01 changed on this row (short-title check; notes in brackets moved out of the first line, e.g. Zahn's 'weltl.' = secular song), and the line as it was. |
| Author (Danish originals recheck 2026-12-08) | 1,453 | Laurentius Laurenti; tr. Brorson | Author after the 2026-12-08 recheck of the "Danish original" rows. |
| Origin evidence (Danish originals recheck 2026-12-08) | 1,448 | Malling: German original 'O süßes Gnaden-Wort, das Jesu Mund | What that recheck rests on (hymnal registers, salmehistorie, web sources). |
| DDS 2002: author, year (2026-12-09) | 451 | Thomas Kingo, 1689 | Author and year as Den Danske Salmebog (2002) credits them. |
| Högmarck 1736 (2026-12-09) | 272 | 1695 no. 229: original DE-00015 (Selnecker); Swedish by Swed | What Högmarck, Psalmopoeographia (1736), says of the Swedish hymn and its author. |
| Nordic tune(s) (index v2, 2026-12-09) | 663 | DK-T0335 H.O.C. Zinck 1801 — "Bryd frem, mit hjertes trang a | The hymn's melody or melodies in the Nordic tune index (v2): Zahn number or Nordic tune ID. |
| Year (2026-12-09) | 3,206 | 1740 | Earliest known year of the text (2026-12-09 dating pass; later passes v186–v190 filled the last gaps). |
| Year kind (2026-12-09) | 3,206 | printed by | What that year is: printed in (a dated book), written, author's death year (latest possible), mentioned in (a source), printed by, etc. |
| Year source (2026-12-09) | 3,206 | Pontoppidan 1740 | The book, register or page the year comes from. |
| 1695 / 1819 pair (2026-12-09) | 335 | 1695 form SV-0476 (1695 no. 99) links the same DE-00513 | The same hymn in the Swedish 1695 and 1819 hymnals (our IDs). |
| Malling, Dansk Salmehistorie (2026-12-09) | 502 | «Ak, Himmelsøde Ord» — German original «O susses gnaden-wort | What Malling, Dansk Salmehistorie, says of the hymn (author, source, year). |
| Skaar, Norsk Salmehistorie (2026-12-09) | 659 | Skaar no. 546 «Al Lov og Pris og Ære bør» — German original  | What Skaar, Norsk Salmehistorie (1879–80), says of the hymn. |
| Hauge 1863 (2026-12-09) | 123 | Hauge 1863 register «…dfrem,mitHjertes» → writer no. 131: Lu | Number in Hauge's hymnal (1863). |
| HCH 1927 (Hymnal for Church and Home) (2026-12-09) | 159 | HCH 1927 no. 221: Danish index «Bryd frem mit Hjertes Trang  | Number in the Danish-American Hymnal for Church and Home (1927), and its English text. |
| GGG 2nd ed. (2026-12-09) | 249 | GGG no. 301: Danish title «Bort, verden, af mit sind og øje» | Number in Gamle og nye Psalmer / GGG 2nd edition (the Norwegian-American hymnal), with its melody. |
| koralbogen.dk melodies (2026-12-09) | 309 | no. 031 H.O.C. Zinck [DK-T0335] | The melody or melodies koralbogen.dk gives for the hymn. |
| Bielefeldt 1900 melodies (Psalmebog for Kirke og Hjem) (2026-12-10) | 694 | PKH no. 641: mel. 9b Alle Vegne, hvor jeg vanker (S. Halle)  | Melody number(s) in Bielefeldt, Melodier til Psalmebog for Kirke og Hjem (1900). |
| Thomissøn 1569 (2026-12-10) | 264 | no. 24/5 (Døden og begravelse), fol. 336v; first line 1569:  | Where the hymn is in Hans Thomissøn's Den danske Psalmebog (1569). |
| Jespersen 1573 (2026-12-10) | 60 | first line 1573: «NV er oss Gud miskundelig»; used: Niende s | Where the hymn is in Niels Jespersen's Graduale (1573). |
| Beckman 1845 (2026-12-11) | 582 | Beckman no. 498 · Swedish prints cited: Stockholms Ps. B. 16 | What Beckman, Försök till svensk psalmhistoria (1845), says of the Swedish hymn. |
| Haeffner 1820 melody (2026-12-11) | 583 | no. 498: own melody (Claude 2026-12-11) | Melody number in Haeffner, Svensk Choral-Bok (1820), and its tie to Zahn. |
| Den Danske Salmebog 1953 (2026-12-14) | 722 | no. 503 «Alle vegne, hvor jeg vanker,» — credit (OCR): A. Fr | Number in Den Danske Salmebog (1953) (in copyright: a reference only). |
| Haeffner 1820 scan page (link, 2026-12-14) | 583 | ▶ archive.org, scan page 129 | Link to the page of Haeffner's Svensk Choralbok (1820) that prints the melody this text is sung to (archive.org; label = scan page). |
| Haeffner 1820 scan page (link, 2026-12-14) URL | 583 | https://archive.org/details/haeffner-svensk-choralbok-1820-i | Link carried by 'Haeffner 1820 scan page (link, 2026-12-14)' (as a URL). |
| Landstad 1869 no., scan page (link, 2026-12-16) | 48 | ▶ HathiTrust, scan image 23 | Link to the hymn (by its number in Landstad's Kirkesalmebog, 1869 numbering) in the HathiTrust scan of the Bergen 1899 printing (label = scan image). |
| Landstad 1869 no., scan page (link, 2026-12-16) URL | 48 | https://babel.hathitrust.org/cgi/pt?id=umn.31951m01432797c&s | Link carried by 'Landstad 1869 no., scan page (link, 2026-12-16)' (as a URL). |
| Hauge 1863, scan page (link, 2026-12-16) | 123 | ▶ HathiTrust, scan image 42 | Link to the hymn's first page in the HathiTrust scan of Andreas Hauge's Psalmebog til Kirke- og Huus-Andagt (Skien 1863), found by first line (label = scan image). |
| Hauge 1863, scan page (link, 2026-12-16) URL | 123 | https://babel.hathitrust.org/cgi/pt?id=hvd.ah3al9&seq=42 | Link carried by 'Hauge 1863, scan page (link, 2026-12-16)' (as a URL). |
| Koralpsalmboken 1697, scan page (link, 2026-12-16) | 383 | ▶ archive.org, scan page 28 | Link to the hymn's page in the 1697 melody edition of the Swedish hymnal (Koralpsalmboken, archive.org), found through its register by first line (label = scan page). |
| Koralpsalmboken 1697, scan page (link, 2026-12-16) URL | 383 | https://archive.org/details/koralpsalmboken-1697-swedish-gup | Link carried by 'Koralpsalmboken 1697, scan page (link, 2026-12-16)' (as a URL). |
| German original in Schrader 1731, scan page (link, 2026-12-22) | 108 | ▶ archive.org, scan page 310 | Link to the page of Schrader's hymnal of 1731 that prints the German original of this text (archive.org; label = scan page). Brorson used this hymnal. |
| German original in Schrader 1731, scan page (link, 2026-12-22) URL | 108 | https://archive.org/details/schrader-vollstaendiges-gesang-b | Link carried by 'German original in Schrader 1731, scan page (link, 2026-12-22)' (as a URL). |
| Pontoppidan 1740: writer or translator of the text there (2026-12-24) | 549 | no. 190: Hans Adolph Brorson (confirmed) | Who wrote or translated the hymn as it stands in Pontoppidan's hymnal of 1740, with the hymn number; where nobody is named, the first known printing. For a text whose newer form is Landstad's, this is the older writer. |
| Original title (as named in the source) | 16 | Resonet in laudibus | The German original as the source names it (virsikirja.fi for Finnish). |
| Translator in full (2026-12-28) | 470 | Hans Adolph Brorson | The translator (or writer) with the name written out, where the source prints a shortened one. |
| Translator in full: basis (2026-12-28) | 470 | the site's index of people: other sources print the same per | Where the full name comes from: hymnary.org, the printed abbreviation written out, or (marked probable) general knowledge. |

### scandinavian_tune_links.csv (1,884 rows)

From: Tunes_and_Texts_DATA_2026-12-31_v299.xlsx, sheet 'Scandinavian–Tune links'.

| Column | Filled | Example | Meaning |
|---|---|---|---|
| Text ID | 1,884 | DA-0020 | Project text ID: DE-xxxxx German, DA-/NO-/SV-xxxx Scandinavian. |
| First line | 1,884 | Far dog fort [as printed in Norwegian book] | First line as printed. |
| Zahn no. | 1,884 | 4791 4792 4793 | Zahn melody number as used for joins (variants may be written 25.1; see Zahn no._Original). |
| View tune: Zahn no. | 1,836 | ▶ 4791 (III, p. 191) +2 | Link to the Zahn scan (archive.org) at the tune's page; "+n" = more numbers in the cell. |
| View tune: Zahn no. URL | 1,836 | https://archive.org/details/1508285990bsb11304501/page/191/m | Link carried by 'View tune: Zahn no.' (as a URL). |
| Relation | 1,884 | Zahn: melody listed under the source text | Kind of link (printed with this tune in a hymnal / melody listed under the source text / named as Mel. …). |
| Via DE ID | 1,092 | DE-01597 | German text through which the tune link was inherited. |
| Evidence | 1,884 | Zahn register via Texts sheet | What the link rests on. |
| Status | 1,884 | structural (like EN) | how sure the row is: confirmed / probable / check (see README) |
| Variant family (chosen by incipit) | 0 |  | The variant (a/b/c) of the Zahn melody whose opening matches the printed tune. |
| Owner's review 2026-11-10 | 81 | yes — accepted: 346 (owner 2026-11-10) | The owner's decision on this row in the 2026-11-10 review. |
| Owner's review 2026-11-12 | 59 | Q11: owner — Breitendich p. 71 = Zahn 350a (more ornamented, | The owner's decisions from 2026-11-12 on (decision pages), or a change made on the owner's instructions; dated entries separated by ' | '. |

### scandinavian_english_links.csv (383 rows)

From: Tunes_and_Texts_DATA_2026-12-31_v299.xlsx, sheet 'Scandinavian–English links'.

| Column | Filled | Example | Meaning |
|---|---|---|---|
| Danish text ID | 383 | DA-0402 | DA- text ID. |
| Danish first line | 383 | Over Kedron JEsus træder Med frivillig | First line as printed in Pontoppidan 1740. |
| Where | 383 | Pontoppidan 1740 no. 76 | Source of the Danish text. |
| EN ID (if in our English list) | 36 | EN-00545 | EN ID when the English text is already in EN Texts. |
| English first line | 383 | Over Kidron Jesus treadeth | English first line. |
| hymnary | 71 | ▶ hymnary search | Link to the text on hymnary.org (or a hymnary search on the first line). |
| hymnary URL | 70 | https://hymnary.org/search?qu=Over%20Kidron%20Jesus%20treade | Link carried by 'hymnary' (as a URL). |
| Authors / translator (hymnary) | 381 | T. H. Kingo, 1634-1703 ; J. Jeffrey; M. DeGarmeaux, b. 1958 | Credits on hymnary.org. |
| Earliest year in our hymnals | 276 | 1901 | Earliest hymnal year among our hymnary exports (the public-domain date check). |
| Hymnals | 298 | ELH1996, HCH11927, HFCH1928, HOoS1901, HOoS1926, LHPN1913 | Hymnals (hymnary codes) or source posts the text appears in. |
| hymnary text | 112 | https://hymnary.org/text/over_kedron_jesus_treadeth | hymnary.org text page. |
| hymnary text URL | 73 | https://chapel.blc.edu/comm/gargy/gargy1/KingosPassionHymns. | Link carried by 'hymnary text' (as a URL). |
| Status | 383 | confirmed (Claude 2026-11-10: matched by first-line meaning  | how sure the row is: confirmed / probable / check (see README) |

### de_texts_added.csv (2,260 rows)

From: Tunes_and_Texts_DATA_2026-12-31_v299.xlsx, sheet 'New DE texts'.

| Column | Filled | Example | Meaning |
|---|---|---|---|
| Text ID | 2,260 | DE-05898 | Project text ID: DE-xxxxx German, DA-/NO-/SV-xxxx Scandinavian. |
| First line (KGB 1862 spelling) | 2,260 | Herr! Öffne mir die herzensthür | First line (KGB 1862 spelling). |
| Match key | 2,260 | her ofne mir die herzenstur | Lower-case, umlauts folded, ß→ss, th→t, ey→ei, doubled letters collapsed: used for matching across sources. |
| Source | 2,260 | Kirchen-Gesangbuch 1862, no. 5 | Where the row comes from. |
| Status | 2,246 | provisional — not found in Zahn register | how sure the row is: confirmed / probable / check (see README) |
| Closest Zahn texts | 43 | DE-04517: Öffne mir die Perlenpforten / DE-02277: Herr, höre | Nearest texts in Zahn's list (ID: first line), to show it is not there. |
| Best score | 41 | 0.69 | Similarity of the closest one (1 = identical). |
| Meter (normalized) | 1,053 | 8.8.8.8 | Syllables per line, dot-separated; L.M./C.M./S.M. and D written out. |
| Meter source | 1,055 | its English translations (hymnary), same meter assumed | Where the meter came from (register, tunes, hymnary, inherited). |
| Note | 623 | stanza 5 | Notes. |
| First line before QC (2026-11-13) | 18 | Warum sollen dich so schmerzen (Alt.) | The first line as it stood before the QC fix of 2026-11-13 (filled only where 'First line' / 'English first line' was repaired). |
| First-line QC (2026-11-13) | 3 | title (stanza of the Latin hymn), not a German first line | QC note on the first line (2026-11-13): how it was repaired and how sure (certain / probable), or a flag — NOT A FIRST LINE / NOT AN ENGLISH (GERMAN) LINE / TITLE / check. Rows flagged NOT … are kept, not deleted; leave them out of first-line searches. |
| Author (hymnary, 2026-11-14) | 1,066 | Johannes Olearius | Author, from hymnary.org or (where noted) another source. |
| Author source (hymnary, 2026-11-14) | 1,072 | hymnary German text with the same first line: herr_offne_mir | Where that author comes from. |
| Date (first known) | 301 | by 1876 | Earliest known date of the text. |
| Date source | 301 | hymnary: earliest hymnal listed for the German text (11 hymn | Where that date comes from. |
| Tune (hymnary) | 101 | [Sei uns mit Jubelschalle] | Tune name from hymnary.org. |
| hymnary German text page | 171 | ▶ hymnary (German) | hymnary.org page of the German text, if there is one. |
| hymnary German text page URL | 171 | https://hymnary.org/text/sei_uns_mit_jubelschalle_christkind | Link carried by 'hymnary German text page' (as a URL). |
| Author (hymnary German page, QC2 r4) | 11 | Adriaan Valerius (hymnary German page; ours kept: Caroline H | Author on that hymnary.org German page (QC #2 round 4). |
| Author (Carver post, QC2 r5) | 1,098 | J. Heermann, 1630 | Author named in Carver's Hymnoglypt post (QC #2 round 5). |
| Author check (QC2 r5) | 1,097 | filled from Carver's post (https://matthaeusglyptes.blogspot | How the author was checked. |
| First line, fuller form (Carver post, QC2 r5) | 18 | Freuet euch, ihr Gotteskinder, / preiset mit mir Gottes Mach | Longer form of the first line as Carver gives it. |
| QC2 round 5 (2026-11-16) | 10 | not a duplicate of DE-02258/DE-02259 "Herr Gott Vater im Him | Note from that quality-control round (what was checked or changed). |
| QC2 round 6 (2026-11-16) | 27 | not a duplicate of DE-05616 (probable): Pontoppidan 1740 no. | Note from that quality-control round (what was checked or changed). |
| QC2 round 7 (2026-11-19) | 11 | meter still check (step 4): acrostic hymn; Carver's stanza c | Note from that quality-control round (what was checked or changed). |
| QC2 round 8 (2026-11-19) | 1 | new: Helmbold's Benedictus hymn (12 lines, tune "Nun lob mei | Note from that quality-control round (what was checked or changed). |
| First line before spell check (2026-11-23) | 10 | Salve caput cruentatum, stanza 5 | — |
| Owner review (2026-12-01) | 31 | '(cont.)' removed (scanning/import note). Was: Aufdaß wir he | What the owner's reviews of 2026-12-01 changed on this row (short-title check; notes in brackets moved out of the first line, e.g. Zahn's 'weltl.' = secular song), and the line as it was. |
| Year (2026-12-09) | 2,209 | 1671 | Earliest known year of the text (2026-12-09 dating pass; later passes v186–v190 filled the last gaps). |
| Year kind (2026-12-09) | 2,209 | printed by | What that year is: printed in (a dated book), written, author's death year (latest possible), mentioned in (a source), printed by, etc. |
| Year source (2026-12-09) | 2,209 | Fischer, Kirchenlieder-Lexicon vol. 1, PDF p. 318 (earliest  | The book, register or page the year comes from. |
| Fischer, Kirchenlieder-Lexicon (2026-12-10) | 263 | Fischer vol. 1, PDF p. 318: same writer as DATA | Entry in A. F. W. Fischer, Kirchenlieder-Lexicon (1878–79): author, first printing as Fischer gives them (OCR, read 2026-12-10/12). |
| Writer check (2026-12-10) | 25 | check: Fischer's «Gott Vater, Sohn und Geist, Voll Weisheit, | How our author credit compares with Fischer and the other sources: agrees / differs / added. |
| Fischer–Tümpel (2026-12-10) | 244 | FT IV no. 433 · Johann Olearius · source F (1672) · FT first | Where the text is in Fischer–Tümpel, Das deutsche evangelische Kirchenlied des 17. Jahrhunderts (vol., no.). |
| Fischer–Tümpel match (2026-12-10) | 243 | confirmed: FT poet agrees with DATA writer; score 0.98 (Clau | How sure that match is: confirmed / probable / check / rejected (re-read 2026-12-12). |
| Wackernagel (2026-12-11) | 168 | Wackernagel III no. 1365 · Nie. Herman · W. first line «Lobt | Where the text is in Wackernagel, Das deutsche Kirchenlied (vol., no.). |
| Wackernagel match (2026-12-11) | 164 | confirmed: Wackernagel writer agrees; score 0.93 (Claude 202 | How sure that match is: confirmed / probable / check / rejected (re-read 2026-12-12). |
| Koch 3rd ed. (2026-12-11) | 539 | Koch register «Nun gottlob, es iſt vollbracht» → vol./p. 3,  | Mention in E. E. Koch, Geschichte des Kirchenlieds, 3rd ed. (vol., page). |
| König 1738 (2026-12-11) | 391 | register «Nun Gott lob, eS ist vollbracht alerJamer 4382» (G | Number in J. B. König, Harmonischer Liederschatz (1738), and the melody König gives. |
| Schrader 1731 (2026-12-22) | 131 | p. 50, register: «GOtt lob mein JEsus macht» (first words ag | The hymn in J. H. Schrader, Vollständiges Gesang-Buch (Tondern 1731). Where it was read on the page: number, page, first line as printed and the melody named over it. Otherwise the page given by the book's first-line register; the match then rests on the first words only (probable). |
| Schrader 1731, scan page (link, 2026-12-22) | 130 | ▶ archive.org, scan page 81 | Link to the hymn's page in the archive.org scan of Schrader's hymnal of 1731 (label = scan page). |
| Schrader 1731, scan page (link, 2026-12-22) URL | 130 | https://archive.org/details/schrader-vollstaendiges-gesang-b | Link carried by 'Schrader 1731, scan page (link, 2026-12-22)' (as a URL). |
| Also sung to (Zahn no., 2026-12-26) | 1 | 8632 | Zahn tune under which Zahn prints this text as a second text, although it is not in his register of first lines. |
| Author in full (2026-12-28) | 931 | Johann Gottfried Olearius | The writer with the name written out, where the source prints a shortened one (D. C. v. L. = Daniel Casper von Lohenstein). The printed form stays in the other author columns. |
| Author in full: basis (2026-12-28) | 931 | the site's index of people: other sources print the same wri | Where the full name comes from: a book or website that names the writer of the same hymn, the printed abbreviation simply written out, or (marked probable) general knowledge. |

### becker_psalter_schuetz.csv (159 rows)

From: Tunes_and_Texts_DATA_2026-12-31_v299.xlsx, sheet 'Becker Psalter (Schütz)'.

| Column | Filled | Example | Meaning |
|---|---|---|---|
| Psalm | 159 | 1 | Psalm number (part in brackets). |
| SWV | 159 | 97 | Schütz-Werke-Verzeichnis number (97–255). |
| First line (Schütz 1628/1661) | 159 | Wer nicht sitzt im Gottlosen Rat | First line as titled in the SWV catalogue (Schütz's text). |
| DE ID | 159 | DE-05490 | German text ID (Zahn_texts_and_links Texts) |
| DE first line | 159 | Wer nicht sitzt im gottlosen Rat | First line of that German text in our list. |
| Text author | 152 | C. Becker | Author as Zahn (or our list) gives it. |
| DE source | 159 | Zahn text list | Where the German text comes from (Zahn text list / New DE texts). |
| Schütz tune(s) in Zahn | 99 | 538 | Zahn numbers of Schütz's own melody for this psalm (Schütz 1628 / Becker–Schütz 1661 / Dresden 1676). |
| Other Zahn tunes of the text | 39 | 4514 | Other Zahn melodies printed under the same German text. |
| Carver EN ID | 150 | EN-01577 | EN ID of Carver's translation (Hymnoglypt). |
| Carver English first line | 150 | Who heeds not what th’ ungodly say, | First line of Carver's translation. |
| Carver post (German title) | 150 | Wer nicht sitzt im Gottlosen Rath | Title of Carver's blog post (the German he translated). |
| Carver post date | 150 | 2024-04-30 | Date of the post. |
| Carver note | 19 | Luther's (or another older) text taken into Becker's psalter | How the Carver match was made, or why there is none. |
| Gaps | 61 | no Carver translation; no Schütz melody in Zahn (borrowed tu | What is still missing for this psalm. |

### translators.csv (29 rows)

From: Tunes_and_Texts_DATA_2026-12-31_v299.xlsx, sheet 'Translators'.

| Column | Filled | Example | Meaning |
|---|---|---|---|
| Owner's decision | 0 |  | The owner's decision on this row in the 2026-11-10 review (sheet column was 'Your decision'). |
| Translator (surname key) | 29 | landstad | Translator's surname, lower case, as used to group credits. |
| Nationality (provisional) | 29 | Norwegian | Translator's nationality as far as known; '(?)' = unsure. |
| Credits | 29 | 130 | Number of hymnal credits found for this translator. |

### hymnal_appearances.csv (8,402 rows)

From: Tunes_and_Texts_DATA_2026-12-31_v299.xlsx, sheet 'Hymnal appearances'.

| Column | Filled | Example | Meaning |
|---|---|---|---|
| EN ID | 8,402 | EN-00001 | Project ID of an English text: one per distinct first line per translator. |
| hymnary | 8,402 | ▶ hymnary text | Link to the text on hymnary.org (or a hymnary search on the first line). |
| hymnary URL | 8,402 | https://hymnary.org/text/all_glory_be_to_god_on_high_and_tha | Link carried by 'hymnary' (as a URL). |
| Title | 8,396 | All Glory Be to God on High | Title as printed in the hymnal. |
| Hymnal | 8,402 | CW'21 | Hymnal code (hymnary) or book. |
| Number | 8,400 | 935 | Number in that hymnal. |
| Tune name | 2,747 | ALLEIN GOTT IN DER HÖH SEI EHR | Tune name as printed. |
| Meter | 1,614 | 8.7.8.7.8.8.7 | Meter as printed. |
| Zahn tune | 1,281 | 4457 | Zahn number of the tune printed. |
| View tune: Zahn tune | 1,279 | ▶ 4457 (III, p. 80) | Link to its scan. |
| View tune: Zahn tune URL | 1,279 | https://archive.org/details/1508285990bsb11304501/page/80/mo | Link carried by 'View tune: Zahn tune' (as a URL). |
| Tune match | 2,499 | one Zahn tune (incipit agrees) | How the printed tune was matched to Zahn. |
| Authors | 5,995 | Nikolaus Decius, c. 1485-after 1546; Catherine Winkworth, 18 | Authors/translators as printed. |
| hymnary text ID | 2,593 | all_glory_be_to_god_on_high_who_hath_our | hymnary.org textAuthNumber (URL: hymnary.org/text/<id>). |
| Source | 8,402 | LCMS index via TLH 237 (title sim 1.00) | Where the row comes from. |
| Variant family (chosen by incipit) | 129 | 624 | The variant (a/b/c) of the Zahn melody whose opening matches the printed tune. |
| View tune: Variant family (chosen by incipit) | 129 | ▶ 624 (I, p. 172) | Link to that variant's scan. |
| View tune: Variant family (chosen by incipit) URL | 129 | https://archive.org/details/1508283124bsb11304498/page/172/m | Link carried by 'View tune: Variant family (chosen by incipit)' (as a URL). |
| Translator per Baker 2024 (2026-12-27) | 470 | Catherine Winkworth | Translator named for this hymn of the Evangelical Lutheran Hymn-Book (1912) or The Lutheran Hymnal (1941) in the hymn tables (App. 3.5 and 4.6) of Daniel George Baker, PhD thesis, University of Birmingham, 2024; as given there, with his marks ("*", "att.", "poss."). Letters in square brackets are missing in the thesis, where the cell is cut off; "..." = cut off and not certain. Not all of his names agree with the translator we give. |

### scandinavian_appearances.csv (3,831 rows)

From: Tunes_and_Texts_DATA_2026-12-31_v299.xlsx, sheet 'Scandinavian appearances'.

| Column | Filled | Example | Meaning |
|---|---|---|---|
| Text ID(s) | 3,808 | NO-0001 | Our text ID(s) for this appearance. |
| Hymnal | 3,831 | SLKA1919 | Hymnal code (hymnary) or book. |
| Number | 3,831 | 273 | Number in that hymnal. |
| First line | 3,831 | Af Dybsens Nød jeg raabe maa | First line as printed. |
| Authors | 1,951 | Luther; Landstad | Authors/translators as printed. |
| Tune name | 2,428 | [Ack! hjertans ve] | Tune name as printed. |
| Language | 3,812 | Norwegian | Danish / Norwegian (Bokmål, Nynorsk) / Swedish. |
| Tune resolved (index v2 / Zahn, 2026-12-09) | 2,342 | Zahn 4457 (own melody of SV-0010, whose first line the name  | The melody of this appearance resolved through the Nordic tune index (v2) to a Zahn number or a Nordic tune ID. |
| Scan page (link, 2026-12-16) | 2,082 | ▶ HathiTrust, scan image 93 | Link to this row's page in a public-domain scan of the hymnal (HathiTrust: label = scan image; archive.org: label = scan page). Page rules in songbook_links.csv. |
| Scan page (link, 2026-12-16) URL | 2,082 | https://babel.hathitrust.org/cgi/pt?id=hvd.hn3gdq&seq=93 | Link carried by 'Scan page (link, 2026-12-16)' (as a URL). |

### other_language_texts.csv (3,226 rows)

From: Tunes_and_Texts_DATA_2026-12-31_v299.xlsx, sheet 'Other-language texts'.

| Column | Filled | Example | Meaning |
|---|---|---|---|
| Text ID | 3,226 | FI-0001 | Project text ID: FI- Finnish, IS- Icelandic, FO- Faroese, CS- Czech (Tranoscius tradition), SK- Slovak, PL- Polish, LT- Lithuanian, KL- Greenlandic, ES- Spanish + number. |
| Language | 3,226 | Finnish | Language of the text (Finnish; Czech of the Tranoscius tradition; Slovak). |
| First line | 3,223 | Avaja porttis, ovesi | First line as printed. |
| Translated from | 1,334 | DE-03524 | ID of the text this translates: the German original (DE-), or for Slovak texts the Czech text (CS-) they revise. |
| Relation | 3,226 | translation of German (via Swedish) | How the text relates to its source, or how the text relates to the tune. |
| Link status | 3,226 | confirmed: virsikirja.fi names the original | How sure the link to the German original is, and how it was made (older status kept after "was:"). |
| German first line (our list) | 912 | Macht hoch die Thür | First line of the linked German text, as in our German lists. |
| Original title (as named in the source) | 905 | Macht hoch die Tür | The German original as the source names it (virsikirja.fi for Finnish). |
| Candidates / note | 120 | DE-02638 Ich glaub an Einen Gott allein (Matth. Greiter) / D | For unidentified rows: the credited author's German texts in our lists, as candidates. |
| Author / translator credit (as in the source) | 2,209 | Georg Weissel 1642. Ruots. Jakob Arrhenius 1694. Suom. virsi | Author and translator credit as printed or given by the source. |
| Via Swedish (FI) | 111 | yes: Jakob Arrhenius 1694 | For Finnish: the Swedish translation the Finnish one was made from, if the source says so. |
| First translation into this language | 222 | virsikirjaan 1701 | Who first translated it into this language, and when (as the source gives it). |
| Into the hymnal (year) | 1,139 | 1701 | Year the text entered the Finnish hymnal. |
| Hymnals | 3,220 | Virsikirja 1986 2; Vanha virsikirja 1701 107 | Hymnals (hymnary codes) or source posts the text appears in. |
| Melody note (as printed) | 1,080 | Ruotsissa 1697. | The hymnal's melody note, as printed (Finnish). |
| Vanha virsikirja 1701 no. | 435 | 107 | Number in the old Finnish hymnal (Vanha virsikirja, 1701). |
| 1701 first line (Väinölä stanza index) | 22 | Sun porttis, oves avaja | First line in the 1701 hymnal, from Väinölä's stanza index. |
| 1701 match | 22 | probable (Claude, old vs modern Finnish first line) | How sure the 1701 identification is. |
| German original (via CS, for SK) | 40 | DE-00063 | For Slovak texts: the German original reached through the Czech text. |
| Basis | 1,987 | virsikirja.fi (Väinölä, Virsikirjamme virret): original titl | What the German link rests on. |
| Source | 3,226 | virsikirja.fi (Virsikirja 1986, no. 2); credits checked agai | Where the row comes from. |
| Note | 2,403 | QC2 B16 (2026-11-19): was linked to Zahn DE-00730 "Dank sei  | Notes. |
| Melody note: meaning (Claude) | 769 | melody from Sweden, 1697 (Swedish psalmbook) | What the melody note says, in English (folk variant, Swedish psalmbook melody, composer + year…). |
| EZ21 (Evangelický zpěvník 2021): no. / first line | 15 | 415: Ach, zůstaň svou milostí při nás, Pane Kriste | Number and first line (modern form) of the same Czech text in the Evangelický zpěvník 2021 (EZ21), if it is there. |
| EZ21 credits (words | music) | 15 | words: Josua Stegmann, Christliches Gebet Büchlein, 1627 / S | Words and music credits EZ21 gives for that hymn (as printed in its OpenLP export). |
| EZ21 check (2026-11-20) | 15 | agrees: same Czech text; EZ21 credits Josua Stegmann 1627 | What the EZ21 credit says about our German link: agrees / identifies the original / possible / different song. |
| First line before accents (2026-12-04) | 234 | Ach Boze muj, ja jsem zbloudil | The Czech first line as it came from hymnary.org (no diacritics), before the accents were restored. |
| Accents restored (2026-12-04) | 234 | restored (letters unchanged) (Claude 2026-12-04; Tranoscius  | How the accents were restored: word-frequency list plus a read-through, Tranoscius spellings (uo, -ž) kept; 'uncertain' = the source line was misread and the reading should be checked against the print. |
| Melody read (virsikirja.fi, 2026-12-08) | 82 | no. 9: F4 D4 G4 A4 Bb4 Bb4 A4 G4 Bb4 G4 F4 Eb4 D4 C4 Bb3 → Z | The melody as virsikirja.fi names it for the Finnish hymn. |
| Year (2026-12-09) | 1,784 | 1701 | Earliest known year of the text (2026-12-09 dating pass; later passes v186–v190 filled the last gaps). |
| Year kind (2026-12-09) | 1,784 | printed by | What that year is: printed in (a dated book), written, author's death year (latest possible), mentioned in (a source), printed by, etc. |
| Year source (2026-12-09) | 1,784 | year it entered the hymnal (as the source gives it) | The book, register or page the year comes from. |
| Swedish 1695 counterpart (2026-12-09) | 266 | 1695 no. 1 (SV-0378) | The Swedish 1695 hymn the Finnish text corresponds to (our SV- ID and number). |
| 1701 / 1886 pair (2026-12-09) | 654 | 1701 form of 1886 no. 135 (FI-0799) | The same hymn in the Finnish 1701 and 1886 hymnals (our IDs). |
| Hallio 1936 (2026-12-11) | 862 | 1886 no. 135, p. 207: M. Luther 1483—1546; J. Suomalainen t  | What Hallio, Virsikirjamme virret (1936) says of the hymn's origin. |
| koraali.fi 1886 (link, 2026-12-16) | 862 | ▶ koraali.fi, no. 135 | Link to this hymn's full text in the Finnish hymnal of 1886 on koraali.fi, by hymn number (label = number). |
| koraali.fi 1886 (link, 2026-12-16) URL | 862 | https://koraali.fi/1886/135.html | Link carried by 'koraali.fi 1886 (link, 2026-12-16)' (as a URL). |
| koraali.fi 1701 (link, 2026-12-16) | 435 | ▶ koraali.fi, no. 107 | Link to this hymn's full text in the old Finnish hymnal (1701) on koraali.fi, by hymn number. |
| koraali.fi 1701 (link, 2026-12-16) URL | 435 | https://koraali.fi/1701/107.html | Link carried by 'koraali.fi 1701 (link, 2026-12-16)' (as a URL). |
| koraali.fi check (2026-12-16) | 51 | 1701 no. 52 on koraali.fi begins «Linna luja on Jumala»: ano | Where koraali.fi's first line for that number differs much from ours: often another form of the hymn; else check the number. |

### other_language_tune_links.csv (1,110 rows)

From: Tunes_and_Texts_DATA_2026-12-31_v299.xlsx, sheet 'Other-language–Tune links'.

| Column | Filled | Example | Meaning |
|---|---|---|---|
| Text ID | 1,110 | FI-0001 | Project text ID: FI- Finnish, IS- Icelandic, FO- Faroese, CS- Czech (Tranoscius tradition), SK- Slovak, PL- Polish, LT- Lithuanian, KL- Greenlandic, ES- Spanish + number. |
| First line | 1,110 | Avaja porttis, ovesi | First line as printed. |
| Zahn no. | 1,110 | 5844 5845a 5845b 5846 5847 5848 5849 5850 | Zahn melody number as used for joins (variants may be written 25.1; see Zahn no._Original). |
| View tune: Zahn no. | 1,110 | ▶ 5844 (III, p. 552) +7 | Link to the Zahn scan (archive.org) at the tune's page; "+n" = more numbers in the cell. |
| View tune: Zahn no. URL | 1,110 | https://archive.org/details/1508285990bsb11304501/page/552/m | Link carried by 'View tune: Zahn no.' (as a URL). |
| Relation | 1,110 | Zahn: melody listed under the source text | How the text relates to its source, or how the text relates to the tune. |
| Via DE ID | 1,100 | DE-03524 | German text through which the tune link was inherited. |
| Evidence | 1,110 | Zahn register via Texts sheet (German link from virsikirja.f | The evidence the link rests on. |
| Status | 1,110 | structural (like EN) | confirmed / probable / check / structural (see top of page). |
| Variant family (chosen by incipit) | 9 | variant family: 4360 4361c | All a/b/c forms of one melody, when they fit equally. |

### other_language_appearances.csv (2,107 rows)

From: Tunes_and_Texts_DATA_2026-12-31_v299.xlsx, sheet 'Other-language appearances'.

| Column | Filled | Example | Meaning |
|---|---|---|---|
| Text ID(s) | 2,107 | FI-0001 | Project text ID: FI- Finnish, IS- Icelandic, FO- Faroese, CS- Czech (Tranoscius tradition), SK- Slovak, PL- Polish, LT- Lithuanian, KL- Greenlandic, ES- Spanish + number. |
| Hymnal | 2,107 | Virsikirja 1986 | Hymnal. |
| Number | 2,107 | 2 | Hymn number in that hymnal. |
| First line | 2,104 | Avaja porttis, ovesi | First line as printed. |
| Authors | 1,307 | Georg Weissel 1642 | Author credit as given by the hymnal. |
| Language | 2,107 | Finnish | Language of the text (Finnish; Czech of the Tranoscius tradition; Slovak). |
| Scan page (link, 2026-12-16) | 1,435 | ▶ archive.org, scan page 17 | Link to this row's page in a public-domain scan of the hymnal (HathiTrust: label = scan image; archive.org: label = scan page). Page rules in songbook_links.csv. |
| Scan page (link, 2026-12-16) URL | 1,435 | https://archive.org/details/heczko-1865-1914-reprint/page/n1 | Link carried by 'Scan page (link, 2026-12-16)' (as a URL). |

### tune_names_to_zahn.csv (1,881 rows)

From: Tunes_and_Texts_DATA_2026-12-31_v299.xlsx, sheet 'Tune names → Zahn'.

| Column | Filled | Example | Meaning |
|---|---|---|---|
| Tune name (hymnary) | 1,881 | OLD HUNDREDTH | Tune name on hymnary.org. |
| Incipit (scale degrees) | 1,833 | 117651233332143 | Opening notes as scale degrees (hymnary). |
| Uses | 1,783 | 37 | How many hymnal appearances use this name. |
| Zahn no. | 588 | 368 | Zahn melody number as used for joins (variants may be written 25.1; see Zahn no._Original). |
| View tune: Zahn no. | 588 | ▶ 368 (I, p. 105) | Link to the Zahn scan (archive.org) at the tune's page; "+n" = more numbers in the cell. |
| View tune: Zahn no. URL | 588 | https://archive.org/details/1508283124bsb11304498/page/105/m | Link carried by 'View tune: Zahn no.' (as a URL). |
| Status | 1,881 | same opening, meter and source (hymnary comparison, 2026-12- | how sure the row is: confirmed / probable / check (see README) |
| Zahn candidates | 664 | 368 | Zahn melodies that fit the name and opening. |
| View tune: Zahn candidates | 664 | ▶ 368 (I, p. 105) | Link to the first candidate. |
| View tune: Zahn candidates URL | 664 | https://archive.org/details/1508283124bsb11304498/page/105/m | Link carried by 'View tune: Zahn candidates' (as a URL). |
| Incipit scores | 557 | 8359:1.00 | Opening similarity per candidate. |
| Zahn texts with this name | 588 | DE-05610 | German texts whose first line is the tune name. |
| Name match | 1,783 | name~ | How the name matched (= exact, ~ close). |
| QC2 round 7–8 (2026-11-19) | 24 | probable — chosen by incipit between DIFFERENT Zahn melodies | Note from that quality-control round (what was checked or changed). |
| Note (2026-12-08) | 143 | Found by comparing hymnary's notes with all 9,459 Zahn openi | Note from the 2026-12-08 check. |

### tune_evidence.csv (531 rows)

From: Tunes_and_Texts_DATA_2026-12-31_v299.xlsx, sheet 'Tune evidence'.

| Column | Filled | Example | Meaning |
|---|---|---|---|
| Text ID | 531 | EN-00005 | Project text ID: DE-xxxxx German, DA-/NO-/SV-xxxx Scandinavian. |
| First line | 180 | Bryd frem, mit Hjertes Trang at lindre [as printed in Norweg | First line as printed. |
| Hymnal | 280 | ELHB | Hymnal code (hymnary) or book. |
| Number | 280 | 1 | Number in that hymnal. |
| Tune name | 280 | HERR JESU CHRIST, DICH ZU UNS WEND | Tune name as printed. |
| Source of evidence | 531 | ELHB 1911 music edition, tune header | Where the evidence was found. |
| Evidence (as printed) | 531 | And bless us , more than in past days , | The words as printed. |
| Zahn no. | 178 | 3735b | Zahn melody number as used for joins (variants may be written 25.1; see Zahn no._Original). |
| View tune: Zahn no. | 178 | ▶ 3735b (II, p. 487) | Link to the Zahn scan (archive.org) at the tune's page; "+n" = more numbers in the cell. |
| View tune: Zahn no. URL | 178 | https://archive.org/details/1508284209bsb11304500/page/487/m | Link carried by 'View tune: Zahn no.' (as a URL). |
| Why | 178 | composer neander | Reason for the suggestion. |
| Candidates (score) | 488 | 624:0 | Candidate Zahn tunes with scores. |
| Existing printed-tune link | 199 | 624 | Zahn tune already linked from the hymnals. |
| View tune: Existing printed-tune link | 199 | ▶ 624 (I, p. 172) | Link to that tune. |
| View tune: Existing printed-tune link URL | 199 | https://archive.org/details/1508283124bsb11304498/page/172/m | Link carried by 'View tune: Existing printed-tune link' (as a URL). |
| Linked DE | 13 | DE-02471 | German text currently linked. |
| Suggested DE | 8 | DE-03466 | German text the evidence points to. |
| Status | 531 | no agreement | how sure the row is: confirmed / probable / check (see README) |

### zahn_tunes.csv (9,538 rows)

From: Master_File_linked_v39.xlsx, sheet 'Sheet1'.

| Column | Filled | Example | Meaning |
|---|---|---|---|
| Zahn no. | 9,538 | 1 | Zahn's tune number as printed (a/b/c… = variant forms). This is the ID used by every link table. |
| Sort key | 9,538 | 1 | Zahn number without its a/b/c letter, for sorting. |
| Vol. | 9,538 | 1 | Zahn volume (1–5). |
| Zahn page | 9,538 | 5 | Printed page in that volume. |
| Meter type | 9,537 | Zweizeilig, jambisch | Zahn's meter class (lines, foot). |
| Syllable pattern | 9,381 | 8.8 (9.9) | Syllables per line, dot-separated (the tune's meter). |
| Relation | 5,526 | Zu demselben Text | Kind of link (printed with this tune in a hymnal / melody listed under the source text / named as Mel. …). |
| Text incipit | 9,538 | Ich wollt, daß ich daheime wär | First line of the text Zahn prints the melody under. |
| Text author | 8,250 | H. v. Laufenberg | Author as Zahn (or our list) gives it. |
| Composer / attribution | 4,881 | Mel. nach Dr. Arnolds Übertragung | As printed by Zahn. |
| First source (as cited by Zahn) | 9,537 | Straßburger Handschrift 1430 | Zahn's citation of the earliest source. |
| Source year | 9,468 | 1430 | Year of the first source (as printed). |
| Key signature | 9,537 | 1b | e.g. 2b, 1#, 0. |
| Time signature | 9,304 | C | As printed. |
| First note | 9,536 | D4 | First note of the melody. |
| Final note | 9,536 | D4 | Last note (usually the tonic). |
| Melodic incipit | 9,536 | D4 G4 F4 D4 C4 C4 F4 G4 A4 F4 Bb4 A4 G4 | Opening notes, scientific pitch (C4 = middle C). |
| Later sources | 5,430 | Wackernagel 1860; Hille 1886 | Later sources Zahn cites. |
| Notes | 9,147 | Manuscript burned 1870; melody after Arnold's transcription. | Extraction notes. |
| Confidence | 9,538 | high (Claude, 2026-12-28) | Extraction confidence (high / medium / low). |
| Source_File | 9,538 | zahn1rest\zahn_vol1_p5-12.csv | CSV the row was extracted from. |
| Bibl. no. | 9,474 | 1324 | Number of that source in the vol. VI bibliography (zahn_vol6_sources_linked.csv). |
| Bibl. short form | 9,474 | Hommel, Volkslieder 1864 | Short form of the vol. VI bibliography entry. |
| Bibl. link | 9,537 | not in vol 6 | How the source was matched: auto / checked / likely / unclear / not in vol 6. |
| Duplicate of row | 79 | 2 | Set when the same Zahn no. was transcribed twice; ignore that row. |
| Standard citation | 9,474 | Hommel, Volkslieder 1864, Nr. 247 | Citation: source + number. |
| Zahn corrections (Erg./Nachträge) | 609 | [Bd. V Erg. A p.389] earlier source: Older source found duri | Zahn's own corrections (Ergänzungen/Nachträge) for this tune. |
| Text author (corrected) | 108 | Michael Statler | Text author per Zahn's corrections. |
| Composer (corrected) | 641 | J. G. Schicht (?) / F. Hommel | Corrected by Zahn's Ergänzungen or filled from his composer list (see Composer fill source / check). |
| Earliest source (corrected) | 126 | Babst 1551, II, 37 | Earlier source per Zahn's corrections. |
| Source year (corrected) | 141 | 1551 | From Zahn's corrections. |
| Same melody as (Zahn) | 28 | 1624 | Zahn's own statement that two numbers are the same melody (printed twice). |
| Correction basis | 358 | earlier source — see Zahn corrections column | What the corrected columns rest on. |
| Composer fill source (Zahn vol. V list, 2026-11-07) | 650 | Zahn V Erfinder no. 302 (p. 464), exact no.; Zahn V Erfinder | Entry in Zahn's composer list that names this tune. |
| Composer fill check | 650 | two composers cite it; entry hedges: zugeschrieben | Caveats on that composer entry. |
| Intervals (semitones) | 9,536 | +5 -2 -3 -2 0 +5 +2 +2 -4 +5 -1 -2 | Key-independent incipit: steps between notes (+2 = up a whole tone). |
| Contour (U/D/R) | 9,536 | UDDDRUUUDUDD | Up / down / repeat shape of the incipit. |
| Same opening as (melodic search) | 639 | 85 3125 | Other Zahn nos. whose first 10+ intervals are the same (or differ by one note). |
| Same tune in another key? (melodic search) | 200 | 3335 | Other Zahn nos. with the same notes relative to the final note. |
| Incipit correction (2026-11-10) | 7 | 2026-11-13 Final note was: E4 — Zahn vol. I p. 6 (BSB scan 1 | Old incipit and the scan it was corrected from. |
| QC check (2026-11-13) | 262 | twin rows 14/15 agree now (final note D4, read on the scan) | Result of the 2026-11-13 check of this tune row against the Zahn scans and the vol. 6 bibliography: leap printed in Zahn (correct), twin rows reconciled, source year slip corrected, or year/link OK or to check. |
| Composer fill recheck (QC2 2026-11-14) | 650 | J. G. Schicht: (?) — tune no. not in the stored part of the  | Re-reading of the composer fill against Zahn's composer list (QC #2, B04): kept, marked (?) or removed, with the reason. |
| Incipit correction (QC2 r3 2026-11-14) | 7 | was: D5 B4 A4 G4 D4 F#4 F#4 E4 D4 G4 F#4 G4 C5 B4 A4 — Zahn  | Correction to the opening notes from the scan (QC #2 round 3). |
| Page correction (QC2 r4 2026-11-15) | 1 | 504 (heading, number, composer and source on p. 504 — BSB OC | Correction to the Zahn page (QC #2 round 4). |
| Incipit correction (QC2 r4 owner 2026-11-16) | 20 | was: A4 A4 A4 B4 A4 A4 G#4 A4 A4 B4 C5 B4 — Zahn vol. 1 p. 9 | Correction to the opening notes, checked by the owner on the scan. |
| Incipit correction (QC2 r5 owner 2026-11-16) | 3 | was: F4 D5 Bb4 Eb5 Bb4 G4 A4 Bb4 D5 C5 A4 Bb4 C5 F4 Bb4 A4 G | Correction to the opening notes, checked by the owner on the scan. |
| Incipit correction (QC2 r6 owner 2026-11-16) | 5 | was: C5 B4 E5 D#5 C5 E5 C5 A4 G4 F#4 E4 G4 A4 B4 B4 C#5 — Za | Correction to the opening notes, checked by the owner on the scan. |
| Incipit check (tune checker, owner) | 390 | completed: the stored notes were right but stopped short; ow | The opening notes checked by the owner, who played them from the Zahn scan on a keyboard: verified, corrected or completed; with the date, the earlier confidence and the notes as they were before. |
| Text incipit (corrected) | 1 | Heiliger, allmächtiger, ewiger Schöpfer | First line as the site shows it, where the printed one carries a label or lists two texts; empty = as printed. The reason stands in "Correction basis". |
| Incipit check (Zahn's page and Schütz 1661, 2026-12-27) | 96 | right: the same as the soprano of Schütz 1661 in the notes c | Check of the opening notes of the psalm tunes by Heinrich Schütz: whether they were right or corrected, how that was found (read again on Zahn’s page, or the same as the music of 1661), and the notes and confidence as they stood before. |
| Incipit check (note reader on Zahn's page, 2026-12-27) | 5,942 | right: the program reads the same notes on Zahn's page, 2026 | Check of the opening notes by a program that reads the notes on the scanned pages of Zahn: whether they were right or corrected, and the notes and confidence as they stood before. In 54 of 54 corrections taken at random the program was right when the page was read by eye. |
| Incipit check (last openings, 2026-12-28) | 3,062 | corrected from Zahn's page, read by eye, 2026-12-28. Confide | Check of the opening notes that the first program run left open: whether they were right or corrected, how they were read (by program or by eye on the scanned page of Zahn), and the notes and confidence as they stood before. Also notes on key signatures and page numbers put right. |
| Opening: note lengths | 9,459 | r4 4 4 8 8 4 4 4 4 4 4 4 8 8 | The note lengths, rests and bar lines of the opening, in the order of the notes in "Melodic incipit": B breve, 1 whole, 2 half, 4 quarter, 8, 16 and 32 shorter notes; a dot after the number = dotted note; t = note of a triplet; r before the number = rest; | = bar line; g = small ornament note; c = chant note without a fixed length. Small ornaments that are not in the list of notes are left out. Read on the scanned pages of Zahn. |
| Lengths: confidence | 9,459 | high (Claude, 2026-12-28) | How the note lengths were read and how sure they are: by program with the doubtful places read by eye, or wholly by eye (Claude). |
| Incipit check (note lengths, 2026-12-28) | 300 | lengths read by eye on Zahn's page, 2026-12-28. | What the reading of the note lengths put right in the notes and key signatures, with the old values. |
| Composer in full (2026-12-28) | 4,932 | Johann Gottfried Schicht; Friedrich Hommel (?) | The composer with the name written out, where Zahn prints a shortened one (Mel. v. Beutler = Johann Gotthold Bernhard Beutler). A question mark means that Zahn is not sure. The printed form stays in the other composer columns. |
| Composer in full: basis (2026-12-28) | 4,932 | the site's index of people: other sources print the same per | Where the full name comes from: mostly Zahn's own list of composers (vol. V); names marked probable rest on less. |
| Final note check (Zahn's page, 2026-12-29) | 1,202 | read on Zahn's page, was empty (top voice of the setting) (C | Whether the final note was looked at on the scanned page of Zahn, and what stood there before (all volumes; empty where the program's reading of the whole melody agreed). |
| Same melody as (whole melodies compared, 2026-12-31) | 698 | 978 (small differences) | Other Zahn numbers with the same melody, found by comparing all whole melodies in our data with each other (key, note lengths and repeated notes do not count). No remark = the same notes; small differences = some notes differ; probable = part of the melody differs more; other mode = the same steps in major and minor, or in another mode; longer / shorter form = one melody holds the other. another form, says Zahn = Zahn himself calls one a reworking, simplification or other form of the other. The pairs Zahn himself names as the same are in "Same melody as (Zahn)". Pairs that were looked at and not counted as the same are not given here. |
| Composer from the same melody under another number (2026-12-31) | 78 | Nikolaus Hasse (Zahn 1149) | Composer whom Zahn names without doubt for the same melody under another number (given in brackets), where this number has none or a doubtful one. Our conclusion, not Zahn's statement; probable = the two melodies are only probably the same. |
| Older source under another number (2026-12-31) | 312 | Zahn 8621b: B. Br. 1544. Bl. 99. Choralnoten. (probable) | Another Zahn number with the same melody and an older first source, with that source. "older than the book of the composer named here" = the melody was in print or manuscript before the book of the composer named under this number, so that name needs a check. [year] = year of the source where the citation has another or none. |

### zahn_texts.csv (5,897 rows)

From: Zahn_texts_and_links_v34.xlsx, sheet 'Texts'.

| Column | Filled | Example | Meaning |
|---|---|---|---|
| Text ID | 5,897 | DE-00001 | Project text ID: DE-xxxxx German, DA-/NO-/SV-xxxx Scandinavian. |
| First line (cleaned) | 5,897 | Abba, lieber Vater, höre | German first line, OCR-corrected; register spelling kept in Register spelling(s). |
| Match key | 5,897 | aba lieber vater hore | Lower-case, umlauts folded, ß→ss, th→t, ey→ei, doubled letters collapsed: used for matching across sources. |
| Register spelling(s) if different | 546 | Ach Gott, ich falle dir zu Fuße | Spelling in Zahn's register when the cleaned first line differs. |
| Text author | 4,405 | B. Schmolck | Author as Zahn (or our list) gives it. |
| Meter (syllables) | 4,651 | 8.7.8.7.7.7 | Syllables per line. |
| Meter type | 4,748 | Sechszeilig, trochäisch | Zahn's meter class (lines, foot). |
| Own tunes (n) | 5,897 | 1 | Number of Zahn melodies printed under this text. |
| Also-sung-to tunes (n) | 5,897 | 0 | Number of other melodies the register says it was sung to. |
| Own tunes (Zahn nos.) | 4,748 | 3670 | Melodies Zahn lists under this text (written for it). |
| Also-sung-to tunes (Zahn nos.) | 1,992 | 3448a | Melodies the register says the text is also sung to. |
| Earliest own-tune year | 5,880 | 1738 | Year of the earliest of its own melodies; for a text without a melody of its own ('Own tunes (n)' = 0), of the earliest melody it was also sung to, which says nothing about the age of the text. |
| Earliest own tune (Zahn no.) | 5,880 | 3670 | That melody. |
| Earliest own-tune source | 5,880 | König 1738, S. 132 | Its source. |
| Register page(s) | 5,897 | 501 | Page in Zahn's vol. V text register. |
| Register notes | 51 | see Ergänzungen vol. II, p. 638 | Note in the register. |
| First line cleaned? | 519 | yes | yes = the first line was corrected. |
| Cleanup source | 530 | first line corrected from master incipit of Zahn 2747 | How it was corrected. |
| Meter (normalized) | 5,754 | 8.7.8.7.7.7 | Syllables per line, dot-separated; L.M./C.M./S.M. and D written out. |
| Meter source | 5,754 | Zahn register | Where the meter came from (register, tunes, hymnary, inherited). |
| Author note (QC2 2026-11-14) | 50 | hymnary credits: Friedrich Layritz (filled; owner OK 2026-11 | Note on the author attribution (QC #2). |
| First line correction (QC2 r4 2026-11-15) | 103 | NOT A FIRST LINE | Corrected first line (QC #2 round 4). |
| First line correction basis | 103 | register OCR junk (page/volume note or a single word), not a | Basis for that correction. |
| First line correction (QC2 r5 2026-11-16) | 16 | Preist, Menschen, Gott durch eure Lieder | Corrected first line (QC #2 round 5). |
| First line correction basis (QC2 r5) | 16 | certain: the register line itself reads "Preist, Menschen, G | Basis for that correction. |
| Author (Carver post, QC2 r5) | 99 | Anon., 1673? | Author named in Carver's Hymnoglypt post (QC #2 round 5). |
| Author basis (Carver post, QC2 r5) | 100 | Carver: anonymous (Zahn none) — https://matthaeusglyptes.blo | Basis for the author taken from Carver's post. |
| First line correction (QC3 2026-11-20) | 28 | Allmächtiger, ewiger Gott | Corrected first line (QC #3: OCR damage in Zahn's register; the register spelling is kept in "Register spelling(s) if different"). |
| First line correction basis (QC3) | 28 | QC3 2026-11-20: register OCR "Allmäthtiger, ewiger Gott" → " | Basis for that correction. |
| First line before spell check (2026-11-23) | 28 | Ach | — |
| Owner review (2026-12-01) | 62 | Secular song (Zahn's register: 'weltl.'). Was: Ach, Amarylli | What the owner's reviews of 2026-12-01 changed on this row (short-title check; notes in brackets moved out of the first line, e.g. Zahn's 'weltl.' = secular song), and the line as it was. |
| Fischer, Kirchenlieder-Lexicon (2026-12-10) | 904 | Fischer vol. 2, PDF p. 50: same writer as Zahn | Entry in A. F. W. Fischer, Kirchenlieder-Lexicon (1878–79): author, first printing as Fischer gives them (OCR, read 2026-12-10/12). |
| Wackernagel (2026-12-11) | 702 | Wackernagel V no. 695 · Ioh. Mühlmann · W. first line «A<4 G | Where the text is in Wackernagel, Das deutsche Kirchenlied (vol., no.). |
| Wackernagel match (2026-12-11) | 702 | confirmed: Wackernagel writer agrees; score 1.00 (Claude 202 | How sure that match is: confirmed / probable / check / rejected (re-read 2026-12-12). |
| Schrader 1731 (2026-12-22) | 708 | p. 320, register: «Ach alles was himmel» (first words agree; | The hymn in J. H. Schrader, Vollständiges Gesang-Buch (Tondern 1731). Where it was read on the page: number, page, first line as printed and the melody named over it. Otherwise the page given by the book's first-line register; the match then rests on the first words only (probable). |
| Schrader 1731, scan page (link, 2026-12-22) | 708 | ▶ archive.org, scan page 351 | Link to the hymn's page in the archive.org scan of Schrader's hymnal of 1731 (label = scan page). |
| Schrader 1731, scan page (link, 2026-12-22) URL | 708 | https://archive.org/details/schrader-vollstaendiges-gesang-b | Link carried by 'Schrader 1731, scan page (link, 2026-12-22)' (as a URL). |
| Author (corrected or added, 2026-12-23) | 116 | Joh. Heermann | Writer added from Fischer where Zahn prints none, or put right where he was misread or joined to a namesake; comes before the other author columns. |
| Author basis (2026-12-23) | 116 | Fischer, Kirchenlieder-Lexicon, vol. 1, PDF p. 42 (Claude 20 | Where that writer comes from. |
| Printed in a dated book by (year, 2026-12-23) | 1,884 | 1720 | Year of a dated book that prints this text: the text is at latest from that year. |
| Printed in a dated book: which (2026-12-23) | 1,884 | Schmolck, Freuden-Oel in Traurigkeit, Breslau 1720 (collecte | Where that is stated: the clause in Zahn's notes on a melody, or the page in Fischer. |
| Author in full (2026-12-28) | 3,648 | Benjamin Schmolck | The writer with the name written out, where the source prints a shortened one (D. C. v. L. = Daniel Casper von Lohenstein). The printed form stays in the other author columns. |
| Author in full: basis (2026-12-28) | 3,648 | the site's index of people: other sources print the same wri | Where the full name comes from: a book or website that names the writer of the same hymn, the printed abbreviation simply written out, or (marked probable) general knowledge. |

### zahn_text_tune_links.csv (11,789 rows)

From: Zahn_texts_and_links_v34.xlsx, sheet 'Text-Tune'.

| Column | Filled | Example | Meaning |
|---|---|---|---|
| Link ID | 11,789 | L-00001 | Text–tune link ID. |
| Text ID | 11,789 | DE-00001 | Project text ID: DE-xxxxx German, DA-/NO-/SV-xxxx Scandinavian. |
| First line (as in register) | 11,789 | Abba, lieber Vater, höre | First line as printed in the register. |
| Tune no. (as printed in register) | 11,789 | 3670 | Tune number as printed. |
| Zahn no(s). in master | 11,789 | 3670 | Matching Zahn number(s) in the master file. |
| Match | 11,789 | exact | How the printed number matched the master (exact / letter added …). |
| Relation | 11,789 | written for / borrowed | Kind of link (printed with this tune in a hymnal / melody listed under the source text / named as Mel. …). |
| Tune in Zahn vol. | 11,789 | II | Volume of Zahn that holds the tune (I–V; "V (Ergänzungen)" = the supplements). Not the volume of the register. |
| Register page (Zahn vol. V) | 11,789 | 501 | Page of Zahn's first-line register, which is printed in Band V, pp. 501–556. |
| Register note | 90 | see Ergänzungen vol. II, p. 638 | Register note. |
| Tune meter | 11,595 | 8.7.8.7.7.7 | Meter of the tune. |
| Tune composer / attribution | 6,011 | Mel. bei (von?) König | Composer as Zahn prints it. |
| Tune source year | 11,720 | 1738 | Year of the tune's first source. |
| Zahn: printed twice (identical tune) | 38 | 4198=7843 | Zahn numbers that are the same melody printed twice. |
| Register CSV row | 11,789 | 2 | Row in the register CSV. |
| Tune composer (corrected / filled, master v16) | 807 | G. Weber (?) | Tune composer from Zahn master v16 (corrected, or filled from Zahn's composer list; "(?)" = hedged). |
| Tune source year (corrected, master v16) | 208 | 1698 | Tune source year from Zahn master v16 (corrected). |

### nordic_tunes.csv (685 rows)

From: Nordic_tune_index_v9.xlsx, sheet 'Tunes'.

| Column | Filled | Example | Meaning |
|---|---|---|---|
| Tune ID | 685 | DK-T0001 | Permanent ID of a Nordic melody that is not a Zahn melody: DK-T Danish, NO-T Norwegian, SV-T Swedish, FI-T Finnish (IS-T, FO-T reserved) + number. |
| Name | 685 | Al den gandske Christenhed | The name the melody goes by (usually the first line of the hymn it belongs to), as in the earliest tune book that prints it; for melodies seeded from Den Danske Salmebog 2002 credits, "composer year — hymn". |
| Other names (as printed) | 260 | All den gandske Christenhed / Al den gandske Christenh. / Al | Other names of the melody as the sources print them, separated by " | " (OCR spellings included; the website shows only the clean ones). |
| Tradition | 685 | Danish | Tradition of the melody as the source states it (Danish, Norwegian, Swedish, Finnish, Faroese). |
| Earliest source in our files | 685 | Breitendich 1764 p. 6 | The earliest tune book or hymnal in our files that has the melody, with page or number. |
| All sources | 685 | Breitendich 1764 p. 6; Foltmar 1785 (MS) no. 8 | Every tune book or melody list in our files that has the melody. |
| Origin / composer (as the sources say) | 547 | composed 1852 by N. W. Gade | Composer or origin, as the sources give it. |
| Opening notes read | 114 | Breitendich 1764 p. 6: C5 B4 F4 G4 C5 D5 C5 C5 B4 F4 G4 C5 D | Opening notes read from a tune book page, with the book and number (pitches only). |
| Compared with Zahn | 685 | is Zahn 8573 (confirmed; notes compared, Claude 2026-12-24) | Whether the melody has been compared with Zahn's melodies: "not compared with Zahn (notes not read)" means only that nobody has compared the notes yet. |
| Possible Zahn tune (unconfirmed) | 12 | 1979a | A Zahn melody it may be, not confirmed. |
| Same name elsewhere (not merged) | 21 | DK-T0021 | Other melodies with the same name that were not merged with this one (a shared name alone is not a merge). |
| Status | 685 | seed v1 (2026-12-09): from Breitendich 1764; merged on cross | How and when the entry was made (seed round and source). |

### nordic_names_for_zahn_tunes.csv (445 rows)

From: Nordic_tune_index_v9.xlsx, sheet 'Nordic names for Zahn tunes'.

| Column | Filled | Example | Meaning |
|---|---|---|---|
| Zahn no. | 445 | 1174 | The Zahn melody. |
| Nordic name (as printed) | 445 | Kom, Hedningers Frelser sand | The name a Nordic tune book or hymnal gives this Zahn melody. |
| Source | 445 | Breitendich 1764 p. 1 | The tune book or hymnal, with page or number. |
| Status of the Zahn link | 445 | confirmed | confirmed (opening notes compared, or a source that names the German melody) / probable, with how it was found. |
| Link stated by | 445 | Breitendich 1764 p. 1 | The source that ties the Nordic name to the Zahn melody. |
| Tradition | 445 | DK | DK, NO, SV, FI. |
| Note | 269 | German heading: Nun komm der Heiden Heiland. Status: German  | Note on the link. |

### zahn_sources.csv (1,585 rows)

From: zahn_vol6_sources_linked.csv (Zahn vol. 6 source list, extracted 2026-10-31), sheet '(CSV)'.

| Column | Filled | Example | Meaning |
|---|---|---|---|
| Zahn source no. | 1,585 | 1 | Zahn's running number of the source in vol. 6 (1893); Anhang and manuscript numbers are prefixed (AI-, AII-, H-). |
| Year | 1,585 | 1507 | Year of the source as Zahn prints it (a year in brackets in Zahn is conjectured: see Notes). |
| Short form | 1,585 | Tritonius 1507 | How Zahn cites the source in vols. 1–5. |
| Full title | 1,585 | Melopoiae sive harmoniae tetracenticae super XXII genera car | Title as Zahn prints it. |
| Compiler / editor | 1,178 | Petrus Tritonius | Compiler or editor. |
| Place | 1,545 | Augsburg (Augusta Vindelicorum) | Place of printing (modern German spelling). |
| Printer / publisher | 1,326 | Erhard Oglin | Printer or publisher. |
| Edition / part | 460 | 1. Ausg. | Edition or part. |
| Type | 1,585 | other | hymnal with texts / chorale book / manuscript / liturgy or church order / single print / other. |
| Library / copy location | 1,571 | Kreis- und Stadtbibliothek Augsburg | Where Zahn saw the copy (his remark). |
| Notes | 1,581 | 22 four-part settings of Latin odes; No. 2 (Horace, Jam sati | Short English summary of Zahn's remarks (contents, melodies first printed there, editions). |
| Page | 1,585 | 1 | Printed page of vol. 6 where the entry begins. |
| Confidence | 1,585 | high | How sure the reading of the entry is (high / medium / low). |
| Derived short form (vol 6 run) | 1,585 | [Tritonius 1507] | A short citation form in Zahn's manner, made for this list. |
| Citation variants (vols 1-5) | 904 | Tritonius 1507 (1) | The forms in which vols. 1–5 cite this source, with counts. |
| Rows citing (first source) | 904 | 1 | How many Zahn melodies give this as their first source. |
| Scan page in Zahn vol. 6 | 1,585 | ▶ Zahn VI, p. 1 | The page of vol. 6 on archive.org (Bayerische Staatsbibliothek scan). |
| Scan page in Zahn vol. 6 URL | 1,585 | https://archive.org/details/1508288358bsb11304504/page/1/mod | Link carried by 'Scan page in Zahn vol. 6' (as a URL). |

### zahn_source_scans.csv (575 rows)

From: zahn_source_scans_2026-12-24c.csv (searched online 2026-12-16), sheet '(CSV)'.

| Column | Filled | Example | Meaning |
|---|---|---|---|
| Zahn source no. | 575 | 916 | The source, by its number in zahn_sources.csv. |
| Digitized copy (link) | 575 | https://imslp.org/wiki/Harmonischer_Lieder-Schatz_(K%C3%B6ni | Link to a digitized copy of the book itself (library viewer, catalogue item or IMSLP page). |
| Host | 575 | IMSLP (scan by the Bayerische Staatsbibliothek) | Who hosts the copy, and who scanned it where known. |
| Match with Zahn's entry | 575 | same edition | same edition: year, place and edition agree with Zahn; probable: taken from a catalogue record, not yet opened; another edition: a different year or edition of the same book; check: edition not stated. A part-only copy says which part. |
| What the scan is | 575 | Frankfurt am Main, at the author's cost, 1738, in five files | Title, place, printer, year and edition of the scanned copy, in brief. |
| Found | 575 | 2026-12-16 | Date the link was found. |

### zahn_tune_source_pages.csv (4,785 rows)

From: zahn_tunes.csv + digitized copies (2026-12-17) + mdz_page_labels_2026-12-17e.json, sheet '(CSV)'.

| Column | Filled | Example | Meaning |
|---|---|---|---|
| Zahn no. | 4,785 | 9 | The tune, by its Zahn number. |
| Zahn source no. | 4,781 | 163 | Its first source, by number in zahn_sources.csv. |
| Cited by Zahn | 4,785 | B. Br. 1566, III. Bl. VI | Zahn's citation of the source, with leaf or page. |
| Scan of the page (link) | 4,785 | https://digital.ub.uni-paderborn.de/eab/content/pageview/181 | Link to the scan of that very leaf or page in a digitized copy of the same edition. |
| Leaf / page | 4,785 | part III, leaf VIr | The leaf (r = recto, v = verso) or page linked. |
| How the page was found | 4,785 | leaf read from Zahn; scan found by its leaf label in the lib | How the scan was worked out from Zahn's citation, and what was checked; check = not yet confirmed. |

### zahn_whole_melodies.csv (8,747 rows)

From: zahn_whole_melodies_2026-12-29c.csv, sheet '(CSV)'.

| Column | Filled | Example | Meaning |
|---|---|---|---|
| Zahn no. | 8,747 | 10 | The tune, by its Zahn number. |
| Notes (whole melody) | 8,747 | G4 B4 A4 B4 C5 D5 E5 D5 B4 G4 D5 B4 A4 F4 C4 A4 B4 C5 B4 G4 | All notes of the melody as printed in Zahn; the opening is the checked one of zahn_tunes.csv. |
| Note lengths (whole melody) | 8,747 | 2 4 4 4 4 2. 4 2 2 2 :/ 2 2 2 2 2 4 4 4 4 2 / | Note lengths, rests and bar lines in the order of the notes, with the signs of "Opening: note lengths"; :| and |: are repeat signs. Slurs, fermatas and small ornaments are left out. |
| How the melody was read | 8,747 | by program, not checked note by note; the opening and the fi | By program from the scanned page. Only tunes are listed where the program had no doubt, the opening and the final note agree with the checked ones and there are enough notes for the syllables; single notes may still be wrong. |

## Source tables (one per source read)

### breitendich_1764_melodies.csv (195 rows)

From: Tunes_and_Texts_DATA_2026-12-31_v299.xlsx, sheet 'Breitendich 1764 melodies'.

| Column | Filled | Example | Meaning |
|---|---|---|---|
| Breitendich printed page | 195 | 1 | Page number printed in Breitendich's Choral-Bog (1764). |
| PDF page | 195 | 21 | Page of the PDF scan. |
| Melody heading (as printed) | 195 | Kom, Hedningers Frelser sand | Melody title as printed at the head of the page. |
| Verses | 175 | 8 | Number of stanza lines printed under the melody. |
| German melody (Claude) | 88 | Nun komm der Heiden Heiland | German melody this Danish melody is (Claude's identification by name; '(per Berggreen)' = Berggreen's note names it). |
| View tune: German melody (Claude) | 84 | ▶ 1174 (I, p. 314) by name | Link text for the Zahn scan of the (first) tune in 'German melody (Claude)'. |
| View tune: German melody (Claude) URL | 84 | https://archive.org/details/1508283124bsb11304498/page/314/m | Link carried by 'View tune: German melody (Claude)' (as a URL). |
| DE ID | 85 | DE-03990 | German text ID (Zahn_texts_and_links Texts) |
| German first line (Zahn) | 85 | Nun komm der Heiden Heiland | First line of that German text in Zahn's register. |
| Zahn melodies of that text | 82 | 1174 1175 | All Zahn tunes listed under that German text. |
| View tune: Zahn melodies of that text | 82 | ▶ 1174 (I, p. 314) +1 | Link text for the Zahn scan of the (first) tune in 'Zahn melodies of that text'. |
| View tune: Zahn melodies of that text URL | 82 | https://archive.org/details/1508283124bsb11304498/page/314/m | Link carried by 'View tune: Zahn melodies of that text' (as a URL). |
| Form confirmed in Lindeman 1873 (Norway) | 25 | 1174 | Zahn form of the tune confirmed by the same melody in Lindeman's Koralbog 1873. |
| View tune: Form confirmed in Lindeman 1873 (Norway) | 25 | ▶ 1174 (I, p. 314) | Link text for the Zahn scan of the (first) tune in 'Form confirmed in Lindeman 1873 (Norway)'. |
| View tune: Form confirmed in Lindeman 1873 (Norway) URL | 25 | https://archive.org/details/1508283124bsb11304498/page/314/m | Link carried by 'View tune: Form confirmed in Lindeman 1873 (Norway)' (as a URL). |
| Status | 194 | German melody confirmed by opening notes (read by eye 2026-1 | how sure the row is: confirmed / probable / check (see README) |
| Opening read by eye (disputed melodies only) | 84 | G4 G4 F4 B4 A4 G4 A4 G4 (read 2026-11-10) | Opening notes read on the scan (pitch names, C4 = middle C), with the date read. |
| Notes check | 83 | opening read by eye 2026-11-10 matches Zahn 1174 | Result of comparing that opening with the Zahn incipit. |
| Berggreen no. (10th ed.) | 33 | 65 | Number of the melody in Berggreen (10th edition). |
| German (Berggreen) | 16 | Auf meinen lieben Gott | German melody Berggreen names for it. |
| Berggreen check | 33 | NEW: German melody named by Berggreen | How Berggreen's note compares with our identification: NEW / AGREE / check. |
| Berggreen note (excerpt, OCR) | 33 | Fryd dig, du Kristi Brud (Auf meinen lieben Gott); af Jacob  | Short OCR excerpt of Berggreen's origin note. |
| Owner's review 2026-11-10 | 29 | left as is — low priority — left as recorded (owner 2026-11- | The owner's decision on this row in the 2026-11-10 review. |
| Owner's review 2026-11-12 | 22 | Q14: same tune — Zahn 4297a (owner 2026-11-12) | The owner's decisions from 2026-11-12 on (decision pages), or a change made on the owner's instructions; dated entries separated by ' | '. |
| Opening read 2026-11-12 (Claude) | 9 | Breitendich p. 30 'O Drøvelse, o Hierte-Vee', read: E5 C5 A4 | Claude's reading of the melody's opening notes on the Breitendich page image (C4 = middle C) and the comparison with the Zahn incipit; dated entries. |
| Scan page (link, 2026-12-14) | 195 | ▶ Google Books, p. 1 | Link to this row's page in a public-domain scan of the book (archive.org, nb.no or Google Books; label = scan page or printed page). Page rules in songbook_links.csv. |
| Scan page (link, 2026-12-14) URL | 195 | https://books.google.com/books?id=n8gshbX9KUsC&pg=PA1 | Link carried by 'Scan page (link, 2026-12-14)' (as a URL). |

### breitendich_cross_references.csv (280 rows)

From: Tunes_and_Texts_DATA_2026-12-31_v299.xlsx, sheet 'Breitendich cross-references'.

| Column | Filled | Example | Meaning |
|---|---|---|---|
| Breitendich page (where printed) | 280 | 3 | Breitendich page whose cross-reference list contains this line. |
| Line as OCR read it (tesseract deu_latf) | 280 | Bar glad, du hellige Chriſtenhed. LNel- Jeſu ſode Hukommelſe | The list line as the Fraktur OCR read it: hymn first line … 'Mel.' melody name … 'Pag.' page. |
| Sends to Breitendich page | 280 | 124 | The melody page the line sends the hymn to. |
| Matched 1740 hymn no. | 174 | 4 | 1740 hymn the line was matched to (only when the match score ≥ 75). |
| Match score (0–100) | 280 | 93 | Fuzzy match score between the OCR line's opening and the 1740 first line. |
| 1740 first line | 174 | vaer glad du hellige christenhed | The matched 1740 first line (normalised). |
| Used | 21 | yes | 'yes' = this line was used for a tune decision in DATA v40. |

### foltmar_1785_melodies.csv (93 rows)

From: Tunes_and_Texts_DATA_2026-12-31_v299.xlsx, sheet 'Foltmar 1785 melodies'.

| Column | Filled | Example | Meaning |
|---|---|---|---|
| PDF page | 93 | 8 | Page of the PDF scan. |
| MS page | 92 | 1 | Page number written in Foltmar's manuscript. |
| No. | 92 | 1 | Melody number in Foltmar. |
| Heading (as written) | 93 | Alleeneste Gud i Himmerig | Melody title as written. |
| Verses | 86 | 5 | Number of stanza lines under the melody. |
| Note on the page (read by eye) | 33 | (earlier copy of No. 1) | Any note written on the page, as read. |
| Breitendich 1764 page | 86 | 60 | Page of the same melody in Breitendich 1764. |
| German melody (via Breitendich/Berggreen) | 54 | Allein Gott in der Höh sei Ehr | German melody it is, as identified through Breitendich or Berggreen. |
| DE ID | 51 | DE-00295 | German text ID (Zahn_texts_and_links Texts) |
| Lindeman 1873 no. | 32 | 89 | Number of the same melody in Lindeman's Koralbog 1873. |
| Berggreen no. | 28 | 2 | Number of the same melody in Berggreen. |
| Zahn no. | 54 | 4457 | Zahn melody number (with variant letter) |
| View tune: Zahn no. | 54 | ▶ 4457 (III, p. 80) | Link to the Zahn scan (archive.org) at the tune's page; "+n" = more numbers in the cell. |
| View tune: Zahn no. URL | 54 | https://archive.org/details/1508285990bsb11304501/page/80/mo | Link carried by 'View tune: Zahn no.' (as a URL). |
| Zahn no. from | 54 | Lindeman 1873 form | Where the Zahn number came from (Lindeman form, earliest tune of the text, or Claude's note). |
| Status | 93 | confirmed via Lindeman 1873 form checked on the Zahn scan (C | how sure the row is: confirmed / probable / check (see README) |
| Claude note | 5 | Foltmar: "synges paa Guds Søn er kommen af Himmelen"; openin | Claude's note on an unusual case. |
| Owner's review 2026-11-10 | 4 | yes — accepted: 4430 (owner 2026-11-10) | The owner's decision on this row in the 2026-11-10 review. |
| Scan page (link, 2026-12-14) | 93 | ▶ archive.org, scan page 8 | Link to this row's page in a public-domain scan of the book (archive.org, nb.no or Google Books; label = scan page or printed page). Page rules in songbook_links.csv. |
| Scan page (link, 2026-12-14) URL | 93 | https://archive.org/details/foltmar-dansk-choral-bog-1785-ma | Link carried by 'Scan page (link, 2026-12-14)' (as a URL). |

### foltmar_1785_register.csv (301 rows)

From: Tunes_and_Texts_DATA_2026-12-31_v299.xlsx, sheet 'Foltmar 1785 register'.

| Column | Filled | Example | Meaning |
|---|---|---|---|
| Hymn (register, as read) | 301 | Ach Gud du kiæreste Fader | Hymn first line as read in Foltmar's register. |
| Foltmar page | 276 | 34 | Page the register sends the hymn to. |
| Melody title itself (•) | 72 | • | • = the register line is itself a melody title. |
| Foltmar melody No. | 275 | 33 | Number of the melody on that page. |
| Melody heading | 275 | Frisk op min Siel forsage ej | That melody's heading. |
| German melody | 182 | Frisch auf, mein Seel, verzage nicht | German melody it is (via Breitendich/Berggreen). |
| Zahn no. | 187 | 7578 | Zahn melody number (with variant letter) |
| View tune: Zahn no. | 187 | ▶ 7578 (IV, p. 476) | Link to the Zahn scan (archive.org) at the tune's page; "+n" = more numbers in the cell. |
| View tune: Zahn no. URL | 187 | https://archive.org/details/1508286757bsb11304502/page/476/m | Link carried by 'View tune: Zahn no.' (as a URL). |
| Pontoppidan 1740 no. | 265 | 223 | 1740 hymn matched to this register line. |
| … 1740 first line | 265 | Ach! Gud, du kereste Fader min | First line of that 1740 hymn. |
| … 1740 Mel. | 173 | Frisk op, min siel ec. | The 'Mel.' line printed for it in 1740. |
| … 1740 identified tune | 227 | Frisk op, min siel | Tune identified for it in the 1740 project data. |
| Pontoppidan match | 265 | probable (0.91) | How sure the match to the 1740 hymn is (probable/check, with similarity score). |
| DA Text ID | 94 | DA-0186 | Our Danish text ID for the same hymn. |
| … DA first line | 94 | Af Adams fald er plat forderffd | Its first line in our list. |
| DA match | 94 | probable (1.00) | How sure that match is (with score). |
| Foltmar vs 1740 Mel. | 244 | same melody | Whether Foltmar and the 1740 'Mel.' line give the same melody. |
| Review 2026-11-10 (Claude) | 18 | register line illegible — match unreliable | Claude's judgement of a flagged difference: resolved (same melody) / real difference / match unreliable / check |

### lindeman_1873_older_melodies.csv (77 rows)

From: Tunes_and_Texts_DATA_2026-12-31_v299.xlsx, sheet 'Lindeman 1873 older melodies'.

| Column | Filled | Example | Meaning |
|---|---|---|---|
| Lindeman no. | 77 | 85 | Melody number in Lindeman's Koralbog (1873). |
| Page (PDF) | 77 | 5 | Page of the PDF scan. |
| Melody name (Lindeman) | 77 | Af Høiheden oprunden er | Melody name as printed. |
| Landstad hymns (Salme nos.) | 77 | 140 19 45 71 | Landstad hymnal numbers sung to it, as listed by Lindeman. |
| Opening as read (notes) | 77 | C4 G4 E4 C4 G4 A4 A4 G4 G4 A4 B4 C5 B4 A4 A4 G4 E4 | Opening notes read on the scan (C4 = middle C). |
| German text named by Claude | 49 | DE-05610 Wie schön leuchtet der Morgenstern | German text whose tune this is (Claude's identification). |
| Best tune of that text | 49 | 5873 | Zahn tune of that text whose incipit fits best. |
| View tune: Best tune of that text | 49 | ▶ 5873 (III, p. 565) | Link text for the Zahn scan of the (first) tune in 'Best tune of that text'. |
| View tune: Best tune of that text URL | 49 | https://archive.org/details/1508285990bsb11304501/page/565/m | Link carried by 'View tune: Best tune of that text' (as a URL). |
| Score | 49 | 1 | Incipit similarity (0–1) for that tune. |
| Best Zahn match overall | 77 | 5873 | Best-fitting incipit among all Zahn tunes. |
| View tune: Best Zahn match overall | 77 | ▶ 5873 (III, p. 565) | Link text for the Zahn scan of the (first) tune in 'Best Zahn match overall'. |
| View tune: Best Zahn match overall URL | 77 | https://archive.org/details/1508285990bsb11304501/page/565/m | Link carried by 'View tune: Best Zahn match overall' (as a URL). |
| Overall score | 77 | 1 | Its similarity (0–1). |
| Its text | 77 | Ich bin ja, Herr, in deiner Macht | Text that tune belongs to in Zahn. |
| 2nd/3rd | 77 | 4520 0.92 ; 8359 0.86 | Next best overall matches with scores. |
| Proposed Zahn no. | 60 | 5873 | Zahn number proposed for the melody. |
| View tune: Proposed Zahn no. | 60 | ▶ 5873 (III, p. 565) | Link text for the Zahn scan of the (first) tune in 'Proposed Zahn no.'. |
| View tune: Proposed Zahn no. URL | 60 | https://archive.org/details/1508285990bsb11304501/page/565/m | Link carried by 'View tune: Proposed Zahn no.' (as a URL). |
| Status | 77 | melody confirmed: matches a tune of the German text | how sure the row is: confirmed / probable / check (see README) |
| Re-check 2026-11-09 (contour vs all Zahn tunes of the text) | 14 | 4457 with the repeated 2nd note dropped (F A Bb C … vs F A A | Result of the 2026-11-09 re-check. |
| Zahn scan check 2026-11-10 | 18 | Wie schön leuchtet (8359): Lindeman no. 85 = C G E C G A A G | Result of checking against the Zahn scan on 2026-11-10. |
| Owner's review 2026-11-10 | 11 | left as is — low priority — left as recorded (owner 2026-11- | The owner's decision on this row in the 2026-11-10 review. |

### belsheim_1876.csv (156 rows)

From: Tunes_and_Texts_DATA_2026-12-31_v299.xlsx, sheet 'Belsheim 1876'.

| Column | Filled | Example | Meaning |
|---|---|---|---|
| No. | 156 | 1 | Hymn number in Belsheim's Salmer (1876). |
| Page | 156 | 3 | Page. |
| First line | 156 | Op, thi Dagen nu frembryder | First line as printed. |
| First line source | 156 | K1893 (Landstad numbering) | Where the first line was taken from (K1893 by Landstad number, or read on the page). |
| Landstad (L.) | 144 | 95 | Landstad hymnal number given by Belsheim. |
| Landstad no. status | 144 | confirmed (K1893 first line) | Whether that number was confirmed. |
| Hauge (H.) | 126 | 33 | Hauge hymnal number given. |
| Guldberg (G.) | 62 | 50 | Guldberg hymnal number given. |
| Kingo (K.) | 38 | 54 | Kingo hymnal number given. |
| Tune ("Som:") | 94 | Jeg vil mig Herren love | Melody named after 'Som:'. |
| Original language | 156 | German | Original language of the hymn per Belsheim's note. |
| Author (Belsheim note) | 156 | Johan Anastasius Freylinghausen (1670–1739) | Author named in Belsheim's note. |
| Translator (Belsheim note) | 55 | Brorson | Translator named in Belsheim's note. |
| Bible / note | 73 | Matth. 21, 1–9 | Bible reference or other note. |
| Hymnal refs as read (OCR) | 156 | (8. 95. HD. 4 2 | The hymnal reference line as OCR read it. |
| Parse note | 18 | printed no. read as 39 | Note on how a doubtful number was read. |
| Our text ID | 133 | DA-0092 | Our ID for the same text. |
| Matched by | 133 | K1893 no. = Landstad no. | How it was matched to our text. |
| German candidates (same author, if not identified) | 20 | DE-00306 Aller Welten Herrscher / DE-00356 Allweiser Schöpfe | Zahn texts by the same author, as candidates (not a link). |
| German original (DE ID) | 48 | DE-00415 | German original identified. |
| German original first line | 48 | Auf auf, weil der Tag erschienen | Its first line. |
| German original status | 72 | probable (Belsheim author note + first line) | How sure the German original is. |
| Som: → Zahn (proposed) | 51 | 346 (probable) | Zahn tune proposed from the 'Som:' melody name. |
| View tune: Som: → Zahn (proposed) | 51 | ▶ 346 (I, p. 98) | Link text for the Zahn scan of the (first) tune in 'Som: → Zahn (proposed)'. |
| View tune: Som: → Zahn (proposed) URL | 51 | https://archive.org/details/1508283124bsb11304498/page/98/mo | Link carried by 'View tune: Som: → Zahn (proposed)' (as a URL). |
| Lindeman 1873 → Zahn | 59 | 346 (Lindeman no. 98, re-checked) | Zahn tune of the same melody in Lindeman 1873. |
| View tune: Lindeman 1873 → Zahn | 59 | ▶ 346 (I, p. 98) +1 | Link text for the Zahn scan of the (first) tune in 'Lindeman 1873 → Zahn'. |
| View tune: Lindeman 1873 → Zahn URL | 59 | https://archive.org/details/1508283124bsb11304498/page/98/mo | Link carried by 'View tune: Lindeman 1873 → Zahn' (as a URL). |
| Scan page (link, 2026-12-14) | 156 | ▶ nb.no, p. 3 | Link to this row's page in a public-domain scan of the book (archive.org, nb.no or Google Books; label = scan page or printed page). Page rules in songbook_links.csv. |
| Scan page (link, 2026-12-14) URL | 156 | https://www.nb.no/items/URN:NBN:no-nb_digibok_2022011948057? | Link carried by 'Scan page (link, 2026-12-14)' (as a URL). |

### belsheim_1876_tunes.csv (94 rows)

From: Tunes_and_Texts_DATA_2026-12-31_v299.xlsx, sheet 'Belsheim 1876 – tunes'.

| Column | Filled | Example | Meaning |
|---|---|---|---|
| Belsheim no. | 94 | 2 | Hymn number in Belsheim 1876. |
| Our text ID | 28 | DA-0044 | Our ID for the same text. |
| First line | 94 | Hvorledes skal jeg møde | First line as printed. |
| Som (as read) | 94 | Jeg vil mig Herren love | Melody name after 'Som:' as read. |
| Som (cleaned) | 94 | Jeg vil mig Herren love | Same, spelling corrected. |
| German melody text (DE ID) | 51 | DE-05167 | German text the melody name stands for. |
| German first line | 51 | Vom Himmel hoch da komm ich her | Its first line. |
| Basis | 51 | melody name = German "Vom Himmel hoch da komm ich her" (iden | Why that German text was chosen. |
| Zahn melodies of that text | 51 | 297d 344a 344b 344c 344d 346 | All Zahn tunes of that text. |
| View tune: Zahn melodies of that text | 51 | ▶ 297d (I, p. 81) +5 | Link text for the Zahn scan of the (first) tune in 'Zahn melodies of that text'. |
| View tune: Zahn melodies of that text URL | 51 | https://archive.org/details/1508283124bsb11304498/page/81/mo | Link carried by 'View tune: Zahn melodies of that text' (as a URL). |
| Proposed Zahn no. (earliest own tune) | 51 | 346 | Zahn tune proposed (earliest tune of the text). |
| View tune: Proposed Zahn no. (earliest own tune) | 51 | ▶ 346 (I, p. 98) | Link text for the Zahn scan of the (first) tune in 'Proposed Zahn no. (earliest own tune)'. |
| View tune: Proposed Zahn no. (earliest own tune) URL | 51 | https://archive.org/details/1508283124bsb11304498/page/98/mo | Link carried by 'View tune: Proposed Zahn no. (earliest own tune)' (as a URL). |
| Status | 94 | no German melody identified (Danish/Norwegian melody or not  | how sure the row is: confirmed / probable / check (see README) |
| Lindeman 1873 melody (by Landstad no.) | 58 | No. 122 Jeg vil mig Herren love | Melody Lindeman 1873 gives for the same Landstad number. |
| Lindeman → Zahn | 39 | 346 | Zahn tune of that Lindeman melody. |
| View tune: Lindeman → Zahn | 39 | ▶ 346 (I, p. 98) | Link text for the Zahn scan of the (first) tune in 'Lindeman → Zahn'. |
| View tune: Lindeman → Zahn URL | 39 | https://archive.org/details/1508283124bsb11304498/page/98/mo | Link carried by 'View tune: Lindeman → Zahn' (as a URL). |
| Lindeman status | 58 | no clear Zahn match (probably a Scandinavian melody) | How sure the Lindeman–Zahn match is. |
| Som: proposal vs Lindeman | 39 | same Zahn melody | Whether the 'Som:' proposal and Lindeman agree. |
| Resolved 2026-11-10 (via Lindeman / Zahn scan) | 19 | probable: Zahn 2781 — Lindeman 1873 no. 114 (melody of this  | Outcome when disagreements were resolved on 2026-11-10. |
| Owner's review 2026-11-10 | 10 | yes — accepted: 2781 (owner 2026-11-10) | The owner's decision on this row in the 2026-11-10 review. |

### berggreen_origins.csv (143 rows)

From: Tunes_and_Texts_DATA_2026-12-31_v299.xlsx, sheet 'Berggreen origins'.

| Column | Filled | Example | Meaning |
|---|---|---|---|
| Berggreen no. (10th ed.) | 143 | 1 | Melody number in Berggreen (10th edition). |
| PDF page | 132 | 16 | Page of the PDF scan. |
| Melody title (Berggreen) | 143 | „zum zeugniss frommer Christen, so vor uns gewest sind." Lig | Melody title as printed (OCR). |
| German title (Berggreen) | 47 | Allein Gott in der Höh sei Ehr | German melody title Berggreen gives. |
| DE ID | 41 | DE-00295 | German text ID (Zahn_texts_and_links Texts) |
| German first line (Zahn) | 41 | Allein Gott in der Höh sei Ehr | Matching first line in Zahn's register. |
| Zahn melodies of that text | 40 | 4457 | All Zahn tunes of that text. |
| View tune: Zahn melodies of that text | 40 | ▶ 4457 (III, p. 80) | Link text for the Zahn scan of the (first) tune in 'Zahn melodies of that text'. |
| View tune: Zahn melodies of that text URL | 40 | https://archive.org/details/1508285990bsb11304501/page/80/mo | Link carried by 'View tune: Zahn melodies of that text' (as a URL). |
| Origin note (OCR, Berggreen) | 143 | „zum zeugniss frommer Christen, so vor uns gewest sind." Lig | Berggreen's origin note (OCR, may be garbled). |
| Scan page (link, 2026-12-14) | 136 | ▶ archive.org, scan page 23 | Link to this row's page in a public-domain scan of the book (archive.org, nb.no or Google Books; label = scan page or printed page). Page rules in songbook_links.csv. |
| Scan page (link, 2026-12-14) URL | 136 | https://archive.org/details/berggreen-melodier-1853-1st-ed-f | Link carried by 'Scan page (link, 2026-12-14)' (as a URL). |
| Berggreen 1853 heading (2026-12-14) | 143 | Nr. 1. Vi troe, vi Alle troe paa Gud | The heading over this melody number in Berggreen's four-voice Melodier, 1st ed. (1853), read on the archive.org page image; the 1853 numbers are those of the 10th ed. |
| Zahn tune for the settings link (2026-12-14) | 22 | 4457 (probable: by name — Berggreen names the German text DE | The Zahn tune this melody is, with how sure (always *probable* so far) and why; tune pages link to this page of the scan as a public-domain setting. Empty = not tied to a Zahn tune. |

### kingo_hymnal_melody_lines.csv (59 rows)

From: Tunes_and_Texts_DATA_2026-12-31_v299.xlsx, sheet 'Kingo hymnal melody lines'.

| Column | Filled | Example | Meaning |
|---|---|---|---|
| PDF page | 59 | 15 | Page of the PDF scan (Kingo hymnal, 1833 printing). |
| Column | 59 | 1 | Column of the printed page. |
| Heading (OCR, 2 lines before) | 59 | i faindrægtighed. Kyrie eleiſou, Elev diſſe to Vers, under | Text just above the melody line (OCR, often garbled). |
| Melody line (OCR) | 59 | FF: + ben Melodie; — | The melody line as OCR read it. |
| Kind | 59 | named | named = a melody is named; egen = own melody; forrige = same as the previous hymn. |
| Melody name (OCR) | 51 | i IEſu føde hukommelfe, | The melody name as OCR read it. |
| Melody matched to | 35 | Jesu søde Hukommelse (Breitendich p. 124) | Melody it was matched to (Breitendich page or Lindeman no.). |
| Match score | 50 | 0.74 | Name similarity (0–1). |
| DE ID (via melody) | 18 | DE-03044 | German text of that melody. |
| View tune: DE ID (via melody) | 18 | ▶ 1573 (I, p. 413) by name | Link text for the Zahn scan of the (first) tune in 'DE ID (via melody)'. |
| View tune: DE ID (via melody) URL | 18 | https://archive.org/details/1508283124bsb11304498/page/413/m | Link carried by 'View tune: DE ID (via melody)' (as a URL). |
| German / Zahn (via melody) | 18 | Jesu dulcis memoria | Its German first line (or Zahn no.). |
| First line (OCR) | 57 | j €) su, føde JEfu , dig | Hymn first line as OCR read it. |
| Pontoppidan 1740 no. (same first line) | 29 | 204 | 1740 hymn with the same first line. |
| … its first line | 29 | O! JEsu, søde JEsu, dig | First line of that 1740 hymn. |
| … its Mel. (1740) | 24 | JEsu søde hukommelse. | The 1740 'Mel.' line. |
| … its identified tune (1740 data) | 26 | JESU DULCIS MEMORIA | Tune identified in the 1740 project data. |
| Pontoppidan match | 29 | check (0.77) | How sure the 1740 match is (with score). |
| Kingo vs Pontoppidan melody | 20 | same melody name | Whether the two books name the same melody. |
| DA Text ID (same first line) | 9 | DA-0051 | Our Danish text ID with the same first line. |
| … DA first line | 9 | Jeg arme Synder træde maa | Its first line. |
| DA match | 9 | probable (0.92) | How sure that match is (with score). |
| Review 2026-11-10 (Claude) | 5 | resolved: same melody — Foltmar No. 31 "Mit Haab og Trøst" i | Claude's judgement of a flagged difference: resolved (same melody) / real difference / match unreliable / check |
| Scan page (link, 2026-12-14) | 59 | ▶ archive.org, scan page 19 | Link to this row's page in a public-domain scan of the book (archive.org, nb.no or Google Books; label = scan page or printed page). Page rules in songbook_links.csv. |
| Scan page (link, 2026-12-14) URL | 59 | https://archive.org/details/kingo-kirke-psalme-bog-1833-repr | Link carried by 'Scan page (link, 2026-12-14)' (as a URL). |

### guldberg_1779_melody_lines.csv (159 rows)

From: Tunes_and_Texts_DATA_2026-12-31_v299.xlsx, sheet 'Guldberg 1779 melody lines'.

| Column | Filled | Example | Meaning |
|---|---|---|---|
| PDF page | 159 | 16 | Page of the PDF scan (Guldberg 1779). |
| Hymn no. (Guldberg, OCR) | 104 | 10 | Hymn number in Guldberg's hymnal (1779), as OCR read it. |
| Mel. line (OCR) | 157 | "zu Mel. Ef lidef Bart fad Infkeligt 26. / | The 'Mel.' line as OCR read it. |
| Melody name (OCR) | 159 | Ef lidef Bart fad Infkeligt 26. | The melody name as OCR read it. |
| Melody matched to | 124 | Et lidet Barn saa lysteligt (Breitendich p. 4) | Melody it was matched to (Breitendich page or Lindeman no.). |
| Match score | 159 | 0.6 | Name similarity (0–1). |
| DE ID (via melody) | 83 | DE-01336 | German text of that melody. |
| View tune: DE ID (via melody) | 83 | ▶ 7870 (IV, p. 589) by name | Link text for the Zahn scan of the (first) tune in 'DE ID (via melody)'. |
| View tune: DE ID (via melody) URL | 83 | https://archive.org/details/1508286757bsb11304502/page/589/m | Link carried by 'View tune: DE ID (via melody)' (as a URL). |
| German / Zahn (via melody) | 83 | Ein Kindelein so löbelich | Its German first line (or Zahn no.). |
| First line (OCR) | 159 | Ama heyt min Siel! vær hierteglad ! Mik i | Hymn first line as OCR read it. |
| Next line (OCR) | 144 | bled her Fred gan Jorden 3 Frngt ey jog . | The line after the first line (OCR). |
| Pontoppidan 1740 no. (same first line) | 49 | 216 | 1740 hymn with the same first line. |
| … its first line | 49 | Syng, min mund, bliv stedse ved | First line of that 1740 hymn. |
| … its Mel. (1740) | 49 | Siunge vi af hiertens gr. (Ger incipit: Singe nun, erfreuter | The 1740 'Mel.' line. |
| … its identified tune (1740 data) | 42 | SINGEN WIR AUS HERZENSGRUND | Tune identified in the 1740 project data. |
| Pontoppidan match | 49 | check (0.76) | How sure the 1740 match is (with score). |
| Guldberg vs Pontoppidan melody | 49 | same melody name | Whether the two books name the same melody. |
| DA Text ID (same first line) | 18 | DA-0039 | Our Danish text ID with the same first line. |
| … DA first line | 18 | Hvi vil du dig saa klage | Its first line. |
| DA match | 18 | probable (0.93) | How sure that match is (with score). |
| Review 2026-11-10 (Claude) | 10 | resolved: same melody — Foltmar puts Jesu dine dybe Vunder u | Claude's judgement of a flagged difference: resolved (same melody) / real difference / match unreliable / check |
| Owner's review 2026-11-10 | 0 |  | The owner's decision on this row in the 2026-11-10 review. |
| Scan page (link, 2026-12-14) | 159 | ▶ archive.org, scan page 22 | Link to this row's page in a public-domain scan of the book (archive.org, nb.no or Google Books; label = scan page or printed page). Page rules in songbook_links.csv. |
| Scan page (link, 2026-12-14) URL | 159 | https://archive.org/details/guldberg-psalme-bog-1779-kb-1300 | Link carried by 'Scan page (link, 2026-12-14)' (as a URL). |

### pontoppidan_1740_check.csv (550 rows)

From: Tunes_and_Texts_DATA_2026-12-31_v299.xlsx, sheet 'Pontoppidan 1740 check'.

| Column | Filled | Example | Meaning |
|---|---|---|---|
| Owner's note | 0 |  | The owner's note on this row (sheet column was 'Your note'). |
| No. | 550 | 1 | Hymn number in Pontoppidan's Den nye Psalme-Bog (1740). |
| Page | 550 | 1 | Page. |
| Danish first line (1740) | 550 | Kom, hedningers Frelser sand | First line as printed in 1740. |
| Hymn author (1740 data) | 549 | Martin Luther (based on Ambrose's Veni redemptor gentium) | Author in the 1740 project data. |
| Source title (1740 data) | 218 | NUN KOMM, DER HEIDEN HEILAND | Original (German/Latin) title in the 1740 project data. |
| → German text (from 1740 data) | 164 | DE-03990: Nun komm der Heiden Heiland | Our German text matched to that title. |
| Same Danish text elsewhere (our ID) | 138 | DA-0205 | Our ID for the same Danish text in other hymnals. |
| Its hymnals | 134 | Danish Reformation hymnals (HM 2004 register) | Hymnals where that text appears. |
| → German text (independent) | 45 | DE-03990: Nun komm der Heiden Heiland | German link of that text from other sources (independent check). |
| Reformation books (salmer.dsl.dk) | 108 | Thomissøn 1569 | Danish Reformation hymnals containing it (salmer.dsl.dk). |
| Reformation title (modern spelling) | 108 | Kom hedningers frelser sand | Its title there, modern spelling. |
| HM 2004 no. | 106 | 222 | Number in the Hymnologiske Meddelelser 2004 register. |
| Original per HM 2004 | 65 | German: Nu kom der Heyden heyland | Original first line given by the HM 2004 register. |
| → German text (HM 2004) | 55 | DE-03990: Nun komm der Heiden Heiland | Our German text for it. |
| TEXT check | 549 | AGREE | Whether the 1740 German link agrees with the independent sources. |
| AUTHOR check | 182 | AGREE | Whether the 1740 author agrees with the German text's author in Zahn. |
| Mel. as printed (1740) | 448 | JEsu, kom dog selv ec. | The 'Mel.' line as printed (owner's transcription). |
| Mel. = 1740 hymn no. | 298 | 368 | 1740 hymn whose first line the 'Mel.' line names. |
| Mel. text elsewhere (our ID) | 188 | DA-0207 | Our ID for that melody's text. |
| → its German text | 68 | DE-05167: Vom Himmel hoch da komm ich her | German text of that melody. |
| Identified tune (1740 data) | 447 | NUN KOMM, DER HEIDEN HEILAND | Tune identified in the 1740 project data. |
| View tune: Identified tune (1740 data) | 277 | ▶ 1174 (I, p. 314) by name | Link text for the Zahn scan of the (first) tune in 'Identified tune (1740 data)'. |
| View tune: Identified tune (1740 data) URL | 277 | https://archive.org/details/1508283124bsb11304498/page/314/m | Link carried by 'View tune: Identified tune (1740 data)' (as a URL). |
| Tune ID confidence (1740 data) | 549 | verified | Confidence given in the 1740 data (verified, own_tune, no_match …). |
| TUNE check | 549 | no Mel. printed | Whether the identified tune agrees with the 'Mel.' line's German text. |
| English (1740 data) | 92 | Savior of the Nations, Come | English translation title in the 1740 data. |
| Translator (1740 data) | 178 | William M. Reynolds | Translator in the 1740 data (a few cells hold a title by mistake). |
| ENGLISH check | 92 | AGREE | Whether that English text is in our list and linked to the same German. |
| Breitendich 1764 melody (page) | 189 | Kom, Hedningers Frelser sand (p. 1, via own melody (first li | Breitendich melody (and page) for the hymn. |
| German (Claude, from Breitendich name) | 130 | Nun komm der Heiden Heiland | German melody the Breitendich melody is (Claude, by name). |
| View tune: German (Claude, from Breitendich name) | 124 | ▶ 1174 (I, p. 314) by name | Link text for the Zahn scan of the (first) tune in 'German (Claude, from Breitendich name)'. |
| View tune: German (Claude, from Breitendich name) URL | 124 | https://archive.org/details/1508283124bsb11304498/page/314/m | Link carried by 'View tune: German (Claude, from Breitendich name)' (as a URL). |
| Breitendich TUNE check | 141 | AGREE | Whether Breitendich agrees with the 1740 tune. |
| Kingo hymnal: sung as (OCR) | 29 | Fra Himmelen høyt komme vi nu her (Breitendich p. 10) (PDF p | Melody named in the Kingo hymnal (OCR). |
| Kingo vs 1740 Mel. | 20 | same melody name | Whether Kingo and 1740 name the same melody. |
| Guldberg 1779: Mel. (OCR) | 49 | Mit Barn! feygt den fande Gud (no. 70, PDF p. 68; first-line | Melody named in Guldberg 1779 (OCR). |
| Guldberg vs 1740 Mel. | 49 | same melody name | Whether Guldberg and 1740 name the same melody. |
| Note (2026-11-10) | 14 | probable tune: Zahn 2164 — Breitendich p. 3 = Auf meinen lie | Note from the 2026-11-10 review. |
| Foltmar 1785 melody (register) | 237 | No. 22 Kom Hedningers Frelser sand (p. 23; register 'Kom Hed | Foltmar melody (from his register) for the hymn. |
| Foltmar vs 1740 Mel. | 237 | same melody | Whether Foltmar and 1740 give the same melody. |
| Review 2026-11-10 (Kingo/Guldberg/Foltmar differences) | 24 | Foltmar: resolved: same melody (1740 Mel. cell garbled; tune | Outcome of reviewing the differences on 2026-11-10. |
| Owner's review 2026-11-10 | 8 | yes — accepted: 2164 (Zahn) instead of NUN KOMM, DER HEIDEN  | The owner's decision on this row in the 2026-11-10 review. |
| Owner's review 2026-11-12 | 202 | Q14: Breitendich p. 2 = Zahn 4297a (owner 2026-11-12) | The owner's decisions from 2026-11-12 on (decision pages), or a change made on the owner's instructions; dated entries separated by ' | '. |
| Scan check (2026-12-08) | 550 | page, number, first line and Mel. checked against the scan | What the 2026-12-08 check of the page scan found (page, number, first line, Mel.). |
| Scan page (link, 2026-12-14) | 550 | ▶ archive.org, scan page 19 | Link to this row's page in a public-domain scan of the book (archive.org, nb.no or Google Books; label = scan page or printed page). Page rules in songbook_links.csv. |
| Scan page (link, 2026-12-14) URL | 550 | https://archive.org/details/pont_1740/page/n18/mode/1up | Link carried by 'Scan page (link, 2026-12-14)' (as a URL). |

### pontoppidan_1740_breitendich.csv (189 rows)

From: Tunes_and_Texts_DATA_2026-12-31_v299.xlsx, sheet 'Pontoppidan – Breitendich'.

| Column | Filled | Example | Meaning |
|---|---|---|---|
| No. | 189 | 1 | 1740 hymn number. |
| Danish first line (1740) | 189 | Kom, hedningers Frelser sand | First line as printed in 1740. |
| Mel. as printed (1740) | 122 | (continues tune of Hymn 1/2) | The 'Mel.' line as printed (owner's transcription). |
| Matched via | 189 | own melody (first line) | How the Breitendich melody was found: the hymn's own first line or its 'Mel.' line. |
| Breitendich melody | 189 | Kom, Hedningers Frelser sand | Breitendich 1764 melody title. |
| Breitendich page | 189 | 1 | Its page. |
| German (Claude, from Breitendich name) | 130 | Nun komm der Heiden Heiland | German melody it is (Claude, by name). |
| View tune: German (Claude, from Breitendich name) | 124 | ▶ 1174 (I, p. 314) by name | Link text for the Zahn scan of the (first) tune in 'German (Claude, from Breitendich name)'. |
| View tune: German (Claude, from Breitendich name) URL | 124 | https://archive.org/details/1508283124bsb11304498/page/314/m | Link carried by 'View tune: German (Claude, from Breitendich name)' (as a URL). |
| Identified tune (1740 data) | 156 | NUN KOMM, DER HEIDEN HEILAND | Tune identified in the 1740 project data. |
| View tune: Identified tune (1740 data) | 106 | ▶ 1174 (I, p. 314) by name | Link text for the Zahn scan of the (first) tune in 'Identified tune (1740 data)'. |
| View tune: Identified tune (1740 data) URL | 106 | https://archive.org/details/1508283124bsb11304498/page/314/m | Link carried by 'View tune: Identified tune (1740 data)' (as a URL). |
| Breitendich check | 141 | AGREE | Whether Breitendich agrees with the 1740 tune. |

### neuendorf_translations.csv (70 rows)

From: Tunes_and_Texts_DATA_2026-12-31_v299.xlsx, sheet 'Neuendorf translations'.

| Column | Filled | Example | Meaning |
|---|---|---|---|
| English title | 70 | A Child Is Born in Bethlehem | English title on lutheranchoralebook.com. |
| hymnary | 70 | ▶ hymnary search | Link to the text on hymnary.org (or a hymnary search on the first line). |
| hymnary URL | 70 | https://hymnary.org/search?qu=A%20Child%20Is%20Born%20in%20B | Link carried by 'hymnary' (as a URL). |
| German (or Latin) original | 70 | Ein Kind geborn zu Bethlehem (Puer natus in Bethlehem) | Original first line given on the page. |
| Author / source (as on the page) | 70 | Latin, 13th c.; German, Geistliche Lieder, Leipzig, 1545 | Author/source as given on the page. |
| Neuendorf credit (as on the page) | 70 | Tr. Christopher J. Neuendorf, 2014 | Translation credit as given on the page. |
| Kind | 70 | full translation | full translation / some stanzas / revision or composite. |
| DE ID | 59 | DE-01332 | German text ID (Zahn_texts_and_links Texts) |
| German first line (Zahn texts) | 59 | Ein Kind geborn zu Bethlehem | Matching first line in Zahn's register. |
| Match | 70 | exact | How the printed number matched the master (exact / letter added …). |
| Own tunes (Zahn nos.) | 58 | 192a 192b | Melodies Zahn lists under this text (written for it). |
| View tune: Own tunes (Zahn nos.) | 58 | ▶ 192a (I, p. 53) +1 | Link text for the Zahn scan of the (first) tune in 'Own tunes (Zahn nos.)'. |
| View tune: Own tunes (Zahn nos.) URL | 58 | https://archive.org/details/1508283124bsb11304498/page/53/mo | Link carried by 'View tune: Own tunes (Zahn nos.)' (as a URL). |
| Earliest own tune (Zahn no.) | 59 | 192a | That melody. |
| View tune: Earliest own tune (Zahn no.) | 59 | ▶ 192a (I, p. 53) | Link text for the Zahn scan of the (first) tune in 'Earliest own tune (Zahn no.)'. |
| View tune: Earliest own tune (Zahn no.) URL | 59 | https://archive.org/details/1508283124bsb11304498/page/53/mo | Link carried by 'View tune: Earliest own tune (Zahn no.)' (as a URL). |
| URL | 70 | https://www.lutheranchoralebook.com/texts/a-child-is-born-in | Page address. |
| Page last modified | 70 | 2020-04-26 | Date the page was last changed. |
| Owner's review 2026-11-10 | 19 | left as is — low priority — left as recorded (owner 2026-11- | The owner's decision on this row in the 2026-11-10 review. |

### hm_2004_register.csv (432 rows)

From: Tunes_and_Texts_DATA_2026-12-31_v299.xlsx, sheet 'HM 2004 register'.

| Column | Filled | Example | Meaning |
|---|---|---|---|
| HM no. | 432 | 1 | Number in the Hymnologiske Meddelelser 2004 register of Danish Reformation hymns. |
| DA ID | 239 | DA-0114 | Our Danish text ID. |
| Danish first line (as printed) | 432 | Aff dybhedszens nøedh roeber iegh tiil tigh | Danish first line in the old spelling given by the register. |
| Original first line (as printed) | 225 | Auss tieffer not schrey ich zu dir | Original (German/Low German/Latin) first line given by the register. |
| Original language | 225 | German | Language of that original. |
| Author / source (as printed) | 282 | Ps. 130 - Martin Luther 1524 | Author or source as given by the register. |
| pdf page | 432 | 11 | Page of the register PDF. |
| DE ID | 161 | DE-00513 | German text ID (Zahn_texts_and_links Texts) |
| DE match | 161 | prefix | How the original was matched to our German text (exact/prefix/fuzzy + score). |
| Zahn first line | 157 | Aus tiefer Not schrei ich | First line of that German text in Zahn's register. |
| Line printed in German? | 44 | yes | yes = the Danish book printed the line in German. |
| Same text in Norwegian books (DA/NO ID) | 17 | NO-0151 | Our ID for the same text in Norwegian books. |
| In GGG Danish index | 8 | Lovet være du, Jesus Krist! | Its first line in the GGG Danish index, if listed. |

### chorale_book_1863.csv (190 rows)

From: Tunes_and_Texts_DATA_2026-12-31_v299.xlsx, sheet 'Chorale Book 1863'.

| Column | Filled | Example | Meaning |
|---|---|---|---|
| no | 190 | 1 | Number in the Chorale Book for England (1863). |
| tune | 184 | Allein Gott in der Höh' sei Ehr' | Tune named. |
| german | 190 | Allein Gott in der Höh' sei Ehr' | German first line given. |
| author | 190 | N. von Hofe, 1529 | Author and year given. |
| english | 190 | All glory be to God on High | English first line. |
| hymnary | 190 | ▶ hymnary search | Link to the text on hymnary.org (or a hymnary search on the first line). |
| hymnary URL | 190 | https://hymnary.org/search?qu=All%20glory%20be%20to%20God%20 | Link carried by 'hymnary' (as a URL). |
| DE | 147 | DE-00295 | Our German text ID. |
| de_how | 190 | exact | How the German link was made. |
| tune_text | 182 | DE-00295 | German text the tune name belongs to. |
| zahn | 31 | 4457 | Zahn tune number. |
| View tune: zahn | 31 | ▶ 4457 (III, p. 80) | Link text for the Zahn scan of the (first) tune in 'zahn'. |
| View tune: zahn URL | 31 | https://archive.org/details/1508285990bsb11304501/page/80/mo | Link carried by 'View tune: zahn' (as a URL). |
| en_id | 190 | EN-00001 | Our EN ID. |
| status | 190 | existing EN | Whether the EN text was already in our list, and any difference. |

### elh_handbook.csv (646 rows)

From: Tunes_and_Texts_DATA_2026-12-31_v299.xlsx, sheet 'ELH Handbook'.

| Column | Filled | Example | Meaning |
|---|---|---|---|
| ELH | 646 | 112 | Hymn number in the Evangelical Lutheran Hymnary (1996). |
| English | 646 | A Boy is born in Bethlehem | English first line. |
| EN ID | 294 | EN-02552 | Project ID of an English text: one per distinct first line per translator. |
| hymnary | 294 | ▶ hymnary text | Link to the text on hymnary.org (or a hymnary search on the first line). |
| hymnary URL | 294 | https://hymnary.org/text/a_great_and_mighty_wonder | Link carried by 'hymnary' (as a URL). |
| Original language (detected) | 536 | Danish/Norwegian | Original language, detected from the article. |
| Original first line (ELH Handbook) | 262 | Et Barn er født i Bethlehem, | Original first line quoted in the Handbook article. |
| DE | 186 | DE-01332 | Our German text ID. |
| German link basis | 206 | German first line quoted in the ELH Handbook article (fuzzy) | How it was matched. |
| EN text's German link before | 241 | DE-01340 | German link the EN text had before this check. |
| Result | 186 | EN text not found | AGREE / CONFLICT / EN text not found. |
| Same Scand. text (our ID) | 2 | DA-0188 | Our ID for the Danish/Norwegian original. |
| Its German link | 1 | DE-01332 | That text's German link. |
| German lines quoted in article | 82 | Ein Kind geboren zu Bethlehem. | German lines the article quotes. |
| Translator(s) named | 101 | John Mason Neale | Translators named in the article. |

### elh_handbook_tunes.csv (413 rows)

From: Tunes_and_Texts_DATA_2026-12-31_v299.xlsx, sheet 'ELH Handbook tunes'.

| Column | Filled | Example | Meaning |
|---|---|---|---|
| Tune (ELH Handbook) | 413 | A SOLIS ORTUS* (CHRISTUM WIR SOLLEN LOBEN) | Tune name heading in the ELH Handbook. |
| ELH nos. | 413 | 267 | ELH hymn numbers using the tune. |
| Zahn text with this name | 135 | DE-00015 | Zahn text whose first line is the tune name. |

### elhb_1911_tunes.csv (601 rows)

From: Tunes_and_Texts_DATA_2026-12-31_v299.xlsx, sheet 'ELHB 1911 tunes'.

| Column | Filled | Example | Meaning |
|---|---|---|---|
| ELHB no. | 589 | 1 | Hymn number in the Evangelical Lutheran Hymn-Book. |
| First line (hymnary) | 601 | Lord Jesus Christ, to us attend | First line from hymnary.org. |
| Tune (hymnary) | 529 | HERR JESU CHRIST, DICH ZU UNS WEND | Tune name from hymnary.org. |
| Tune (1911 music ed., OCR) | 370 | SWEET Savior , bless us ere we go ; | Meant to hold the tune name from the 1911 music edition; the OCR often caught a text line instead — unreliable. |
| Meter (1911) | 335 | L. M. | Meter printed in the 1911 music edition (OCR). |
| Composer / source (1911) | 300 | And bless us , more than in past days , | Meant to hold the composer/source line; often a text line (OCR misread) — unreliable. |
| Year | 221 | 1680 | Year printed with the tune (OCR). |

### julian_article_rows.csv (2,936 rows)

From: Tunes_and_Texts_DATA_2026-12-31_v299.xlsx, sheet 'Julian article rows'.

| Column | Filled | Example | Meaning |
|---|---|---|---|
| Julian page | 2,936 | 4 ii | Page of Julian (1907 ed.) the row was taken from. |
| German heading (Julian, OCR) | 2,936 | Christum wir sollen loben schon | German first line heading the article section (OCR). |
| DE ID | 2,792 | DE-00669 | German text ID (Zahn_texts_and_links Texts) |
| Zahn / DB first line | 2,792 | Christum wir sollen loben schon | Matching first line in our German list. |
| Match score | 2,936 | 1 | Similarity (0–1). |
| English first line (Julian, OCR) | 2,936 | To Christ be now our homage paid | English translation first line Julian lists (OCR). |
| Julian list | 2,936 | not in C. U. | Which list Julian puts it in: in C. U. (common use) / not in C. U. |
| Translator | 1,226 | Miss Fry | Translator. |
| Year | 2,409 | 1748 | Year Julian gives. |
| Printed in | 1,341 | Sunday Magazine | Book Julian says it was printed in. |
| Existing EN ID | 913 | EN-05464 | EN text already in our list. |
| hymnary | 2,936 | ▶ hymnary search | Link to the text on hymnary.org (or a hymnary search on the first line). |
| hymnary URL | 2,936 | https://hymnary.org/search?qu=To%20Christ%20be%20now%20our%2 | Link carried by 'hymnary' (as a URL). |
| Proposed action | 2,936 | new EN text | What the import proposed (new EN text / enrich / hold). |
| Confidence | 2,936 | high | Extraction confidence (high / medium / low). |
| Context (Julian, OCR) | 2,909 |  as No. 154 in pt. iii. of the Moravian H. Bk., 1748, No. 21 | Surrounding Julian text (OCR). |
| Applied | 2,936 | new EN-05608 | What was done (e.g. new EN ID). |
| Re-read 2026-11-11 (sub-heading) | 185 | Erwachet, Harf und Psalter → DE-07255 | Result of re-reading Julian's numbered sub-headings (DATA v16). |

### hymnoglypt_left_out.csv (72 rows)

From: Tunes_and_Texts_DATA_2026-12-31_v299.xlsx, sheet 'Hymnoglypt left out'.

| Column | Filled | Example | Meaning |
|---|---|---|---|
| Left out because | 72 | Latin hymn | Why this Hymnoglypt post was not added as a translation. |
| Number | 72 | 2009-10-05 | Number in that hymnal. |
| Post title | 72 | Grates nunc omnes | The post's title. |
| Hymnoglypt URL | 72 | https://matthaeusglyptes.blogspot.com/2009/10/grates-nunc-om | Link carried by 'Hymnoglypt' (as a URL). |

### norsk_salmebok_1985.csv (106 rows)

From: Tunes_and_Texts_DATA_2026-12-31_v299.xlsx, sheet 'Norsk salmebok 1985'.

| Column | Filled | Example | Meaning |
|---|---|---|---|
| NoS 1985 no. | 106 | 5 | Number in Norsk salmebok (1985). |
| Norwegian first line(s) (OCR) | 95 | Gjør døren høy, gjør porten vid | Norwegian first line(s), OCR of the register. |
| Norsk salmebok 2013 no. | 66 | 5 | Number in Norsk salmebok 2013. |
| German author (register) | 106 | Barth, Christian Gottlieb | German author named by the register. |
| Translator(s) (register) | 40 | Holm, Niels Johannes | Translator(s) named by the register. |
| Same text in our list | 42 | NO-0051 | Our ID for the same text. |
| Its German link | 8 | DA-0026 | That text's German link. |
| Candidates (author's Zahn texts, word likeness) | 83 | DE-04299: O Jesu Christ, dein Kripplein ist (0.00) | Zahn texts by the author, ranked by word likeness (suggestions, not links). |
| Author in Zahn | 106 | no | yes = the author has texts in Zahn's register. |
| N13 meter (Haavik) | 66 | 8.8.8.8 | Meter from the N13 meter list. |
| Author's Zahn texts with the same meter (suggestion only) | 8 | DE-01775: Gelobet seist du, Jesu Christ | Zahn texts by the author with the same meter (suggestions). |

### n13_versemaal_haavik.csv (190 rows)

From: Tunes_and_Texts_DATA_2026-12-31_v299.xlsx, sheet 'N13 versemål (Haavik)'.

| Column | Filled | Example | Meaning |
|---|---|---|---|
| N13 no. | 190 | 5 | Number in Norsk salmebok 2013. |
| First line (N13) | 190 | Gjør døren høy, gjør porten vid | First line. |
| Meter (normalized, refrain lines included) | 190 | 8.8.8.8 | Syllables per line, refrain included. |
| Meter without refrain | 190 | 8.8.8.8 | Syllables per line, refrain left out. |
| Our text ID(s) | 41 | DA-0026, NO-0051 | Our IDs for the same text. |

### n13_german_authors_km_2012.csv (83 rows)

From: Tunes_and_Texts_DATA_2026-12-31_v299.xlsx, sheet 'N13 German authors (KM 2012)'.

| Column | Filled | Example | Meaning |
|---|---|---|---|
| German author (register) | 83 | Agricola, Johannes | German author named in the Kirkemøtet 2012 register. |
| KM 2012 no. | 83 | 265 | Number in the Kirkemøtet 2012 proposal. |
| N13 no. | 81 | 277 | Number in Norsk salmebok 2013. |
| Norwegian first line | 83 | Gladelig vil vi halleluja kvede | Norwegian first line. |
| N13 meter | 81 | 11.11.11.11 | Meter from the N13 meter list. |
| Translator(s) | 78 | Landstad, Magnus Brostrup | Translator(s) named in the register. |
| Our text ID(s) | 29 | NO-0052, DA-0308 | Our IDs for the same text. |
| German link now | 23 | DE-00295 | German link those texts have now. |
| Identification (Claude) | 52 | DE-00983: Der Mond ist aufgegangen | German original identified by Claude. |
| Auto: author + meter/composer best | 26 | DE-03055 | Best automatic candidate from author + meter/composer. |
| Auto basis | 26 | meter | What the automatic candidate rests on. |
| Author's Zahn texts | 83 | 3 | How many texts by the author are in Zahn's register. |
| Candidates (scored) | 49 | DE-03055: Jesu, Jehovah, ich such und verlange (meter) | Scored candidates (suggestions, not links). |
| Note | 4 | auto: Schmücke dich (meter + Crüger) — but the Norwegian tit | Notes. |

### troens_rare_klenodie_1894.csv (355 rows)

From: Tunes_and_Texts_DATA_2026-12-31_v299.xlsx, sheet 'Troens rare Klenodie 1894'.

| Column | Filled | Example | Meaning |
|---|---|---|---|
| TrK ID | 355 | TRK-001 | Our ID for the hymn in Troens rare Klenodie. |
| Hymn no. (1894 ed.) | 226 | 1 | Hymn number in the 1894 edition. |
| Hymn no. basis | 355 | first hymn of the book (p. 1); OCR had read "3" — fixed 2026 | How that number was found. |
| Part | 355 | Troens rare Klenodie | Part of the book. |
| Page | 355 | 1 | Page. |
| Scan (Project Runeberg) | 355 | ▶ scan 0047 | Link to the page scan on Project Runeberg. |
| Scan (Project Runeberg) URL | 355 | https://runeberg.org/bhklenodie/0047.html | Link carried by 'Scan (Project Runeberg)' (as a URL). |
| First line (register, OCR) | 355 | Fryd dig! du IEsu Bruud | First line as in the register (OCR). |
| First line (on the page, OCR) | 353 | Fryd dig! du JEsn Brund, Saa stor rn Hlfrre | First line as printed on the page (OCR). |
| Melody (OCR) | 189 | Hiertelig mig nu længer | Melody line as printed (OCR). |
| Register-to-page match score | 355 | 0.88 | How well the register line matches the page line (0–1). |
| Texts in this database (QC 2026-11-13) | 119 | DA-0092 (confident) | Our Danish/Norwegian text IDs for this hymn. |
| Note | 355 | OCR is unproofread: spelling as read by the machine — always | Notes. |

### songbook_links.csv (88 rows)

From: Tunes_and_Texts_DATA_2026-12-31_v299.xlsx, sheet 'Songbook links'.

| Column | Filled | Example | Meaning |
|---|---|---|---|
| Book ID | 88 | EN-01 | Our ID for the book: language code + number. |
| Book (as in our data) | 88 | TLH | Short name of the book as our tables use it. |
| Full title | 88 | The Lutheran Hymnal | Full title of the book. |
| Year | 88 | 1941 | Year of the edition. |
| Lang | 88 | en | Language. |
| Kind | 88 | hymnal | hymnal / chorale book / melody book / reference. |
| Music printed | 80 | SATB | What music the book prints: SATB, melody + bass, melodies, words only. |
| Rows in DATA v190 | 71 | 253 | How many rows of our database refer to the book. |
| Public domain (US) | 88 | no (owner, 2026-12-12) | yes = published before 1931 (owner decisions noted). |
| Scan host | 73 | hymnary.org | Where the scan we link to is hosted. |
| Scan ID / code | 72 | LH1941 | The scan's ID at that host (archive.org identifier, hymnary code, nb.no URN…). |
| Link by | 67 | hymn number | What a page link is built from: hymn number, printed page, scan page. |
| Link template | 66 | https://hymnary.org/hymn/LH1941/{no} | URL pattern, with {no} / {page} / {leaf} to fill in. |
| Example link | 49 | https://hymnary.org/hymn/LH1941/1 | One link built from the template. |
| Example link URL | 39 | https://hymnary.org/hymn/LH1941/1 | Link carried by 'Example link' (as a URL). |
| Link tested | 59 | yes | yes = the example was opened and shows the right page. |
| Status | 88 | appearance link only (in copyright) | confirmed / probable / check / structural (see top of page); in songbook_links.csv: how far the page links are. |
| Settings link? | 87 | no | yes = public domain and prints music, so tune pages may link to its settings; in-copyright books are appearance links only. |
| Notes | 55 | hymnary has page scans. | Notes. |
| Page index (2026-12-14, v195) | 12 | done 2026-12-23 (v253): 53 more openings read, 6 more tied t | How far the page index of this book is (DATA v195): done, or the page rule tested so far. |

### bielefeldt_1900_melodies.csv (272 rows)

From: Tunes_and_Texts_DATA_2026-12-31_v299.xlsx, sheet 'Bielefeldt 1900 melodies'.

| Column | Filled | Example | Meaning |
|---|---|---|---|
| Melody no. | 272 | 1a | Melody number as printed in the book. |
| Name (as printed) | 272 | Vi tro, vi alle tro paa Gud | Name of the melody as printed. |
| Composer (as printed; none = old melody or composer unknown) | 184 | J. P. E. Hartmann | Composer as printed over the melody; empty = old melody or composer not named. |
| Other names printed for this no. (italics) | 23 | I dybest Nød vil jeg til Gud | Other hymns printed (in italics) as sung to this melody. |
| Index link (Nordic tune index v3) | 127 | Zahn 4457 (probable: name) | The Nordic tune index ID or Zahn no. the melody name was linked to on 2026-12-10 (probable: by name). |
| Zahn tune for the settings link (2026-12-14) | 30 | 4457 (probable: by melody name (2026-12-10 melody list, Nord | The Zahn tune this melody is, with how sure (always *probable* so far) and why; tune pages link to this page of the scan as a public-domain setting. Empty = not tied to a Zahn tune. |
| Scan page (link, 2026-12-14) | 272 | ▶ archive.org, scan page 21 | Link to this row's page in a public-domain scan of the book (archive.org, nb.no or Google Books; label = scan page or printed page). Page rules in songbook_links.csv. |
| Scan page (link, 2026-12-14) URL | 272 | https://archive.org/details/Bielefeldt_Melodier/page/n20/mod | Link carried by 'Scan page (link, 2026-12-14)' (as a URL). |
| Page found by | 272 | heading read on the page image (Claude 2026-12-14) | How the page of the melody was found: archive.org's OCR of the heading, or the number read on the page image. |

### haeffner_1820_melodies.csv (296 rows)

From: Tunes_and_Texts_DATA_2026-12-31_v299.xlsx, sheet 'Haeffner 1820 melodies'.

| Column | Filled | Example | Meaning |
|---|---|---|---|
| Melody no. | 296 | 1 | Melody number as printed in the book. |
| Psalms of 1819 sung to it | 296 | 1, 16, 372, 393, 397 | Numbers of the psalms of the Swedish hymnal of 1819 that Haeffner sets to this melody (its own psalm and those marked «se N»). |
| Texts in this database sung to it | 283 | SV-0149, SV-0214, SV-0463, SV-0873, SV-1011 | Our Swedish text IDs sung to this melody. |
| Zahn tune for the settings link (2026-12-14) | 1 | 7377d (probable: opening read on the scan (Claude 2026-12-14 | The Zahn tune this melody is, with how sure (always *probable* so far) and why; tune pages link to this page of the scan as a public-domain setting. Empty = not tied to a Zahn tune. |
| Scan page (link, 2026-12-14) | 296 | ▶ archive.org, scan page 3 | Link to this row's page in a public-domain scan of the book (archive.org, nb.no or Google Books; label = scan page or printed page). Page rules in songbook_links.csv. |
| Scan page (link, 2026-12-14) URL | 296 | https://archive.org/details/haeffner-svensk-choralbok-1820-i | Link carried by 'Scan page (link, 2026-12-14)' (as a URL). |
| Page found by | 296 | number read on the page image (Claude 2026-12-14) | How the page of the melody was found: archive.org's OCR of the heading, or the number read on the page image. |

### kingo_graduale_1699_melodies.csv (47 rows)

From: Tunes_and_Texts_DATA_2026-12-31_v299.xlsx, sheet 'Kingo Graduale 1699 melodies'.

| Column | Filled | Example | Meaning |
|---|---|---|---|
| Printed page | 47 | 15 | Page number as printed in the book. |
| Hymn (heading over the notes, as printed) | 47 | Vi troe allesammen paa en Gud / Himmels Skabere og Jordens | The hymn whose first stanza stands under the notes, as printed (spelling of 1699). |
| Breitendich 1764 melody heading (same name) | 47 | Vi troe allesammen paa een Gud, Himmelens | The Breitendich 1764 melody of the same name, whose identification gives the Zahn tune. |
| Zahn tune for the settings link (2026-12-14) | 47 | 7971 (probable: by name — the Breitendich 1764 melody of the | The Zahn tune this melody is, with how sure (always *probable* so far) and why; tune pages link to this page of the scan as a public-domain setting. Empty = not tied to a Zahn tune. |
| Scan page (link, 2026-12-14) | 47 | ▶ archive.org, scan page 34 | Link to this row's page in a public-domain scan of the book (archive.org, nb.no or Google Books; label = scan page or printed page). Page rules in songbook_links.csv. |
| Scan page (link, 2026-12-14) URL | 47 | https://archive.org/details/gradual-en-ny-almindelig-kirke/p | Link carried by 'Scan page (link, 2026-12-14)' (as a URL). |
| Page found by | 47 | the Graduale's register (archive.org OCR), checked on the pa | How the page of the melody was found: archive.org's OCR of the heading, or the number read on the page image. |

### koralpsalmboken_1697_melodies.csv (29 rows)

From: Tunes_and_Texts_DATA_2026-12-31_v299.xlsx, sheet 'Koralpsalmboken 1697 melodies'.

| Column | Filled | Example | Meaning |
|---|---|---|---|
| Hymn no. (Swedish hymnal 1695) | 29 | 4 | Number of the hymn in the Swedish hymnal of 1695 (and in the 1697 melody edition). |
| Text ID | 29 | SV-0381 | Project text ID: DE-xxxxx German, DA-/NO-/SV-xxxx Scandinavian. |
| First line | 29 | Wij troo uppå en alsmächtigh Gudh | First line as printed. |
| Translated from | 29 | DE-05682 | DE ID of the German original. |
| Zahn tune for the settings link (2026-12-16) | 29 | 7971 (probable: by text — Swedish 1695 no. 4 translates DE-0 | Zahn tune tied to the melody printed with the hymn, with the grounds (probable: by text); used for the tune page's settings links. |
| Scan page (link, 2026-12-16) | 29 | ▶ archive.org, scan page 34 | Link to this row's page in a public-domain scan of the hymnal (HathiTrust: label = scan image; archive.org: label = scan page). Page rules in songbook_links.csv. |
| Scan page (link, 2026-12-16) URL | 29 | https://archive.org/details/koralpsalmboken-1697-swedish-gup | Link carried by 'Scan page (link, 2026-12-16)' (as a URL). |
| Page found by | 29 | the 1697 register (v211), opened on the scan: notes for this | How the page of the melody was found: archive.org's OCR of the heading, or the number read on the page image. |

### lindeman_1875_melodies.csv (180 rows)

From: Tunes_and_Texts_DATA_2026-12-31_v299.xlsx, sheet 'Lindeman 1875 melodies'.

| Column | Filled | Example | Meaning |
|---|---|---|---|
| Melody no. | 180 | 1 | Melody number as printed in the book. |
| Hefte | 180 | 1 | Part (Hefte 1 or 2) of the book. |
| Landstad hymns (Salme nos., as headed) | 178 | 230 | Hymns of Landstad's hymnal the book gives to this melody, by number, as in the heading. |
| First line | 180 | Ak Fader, lad dit Ord | First line as printed. |
| Scan page (link, 2026-12-21) | 180 | ▶ MDZ, scan 7 | Link to the page of the book in the scan of the Bavarian State Library, Munich (MDZ) that prints this melody (label = printed page, or scan image where the label says scan). |
| Scan page (link, 2026-12-21) URL | 180 | https://www.digitale-sammlungen.de/en/view/bsb11309530?page= | Link carried by 'Scan page (link, 2026-12-21)' (as a URL). |
| Zahn's pencil count | 87 | 1 | Running count pencilled in this copy, which came from Zahn's collection (1–88 = the German melodies he counted, vol. 6, p. 524). |
| German melody name pencilled in Zahn's copy | 88 | Christ lag in Todesbanden | Name of the German melody pencilled beside it in the same copy. |
| Zahn tune for the settings link (2026-12-21) | 86 | 7012a (probable: name pencilled in Zahn's copy, and the open | The Zahn tune this melody is, with how sure and why (first line and the source the book names, opening notes where read); used for the settings links on tune pages. *check* = not used as a link yet. Empty = not tied. |
| Note | 20 | no Zahn melody of this text matches the opening | Notes. |
| Page found by | 180 | heading read on the page image (Claude 2026-12-21) | How the page of the melody was found: archive.org's OCR of the heading, or the number read on the page image. |

### layriz_1849_55_melodies.csv (610 rows)

From: Tunes_and_Texts_DATA_2026-12-31_v299.xlsx, sheet 'Layriz 1849-55 melodies'.

| Column | Filled | Example | Meaning |
|---|---|---|---|
| Melody no. | 610 | 1 | Melody number as printed in the book. |
| Volume | 610 | I | Volume of the book. |
| First line (modern spelling) | 610 | Ach Gott und Herr | First line the melody is named after, in modern spelling. |
| Printed page | 610 | 1 | Page of the hymn according to the register. |
| Scan page (link, 2026-12-21) | 610 | ▶ MDZ, vol. I, p. 1 | Link to the page of the book in the scan of the Bavarian State Library, Munich (MDZ) that prints this melody (label = printed page, or scan image where the label says scan). |
| Scan page (link, 2026-12-21) URL | 610 | https://www.digitale-sammlungen.de/en/view/bsb10590753?page= | Link carried by 'Scan page (link, 2026-12-21)' (as a URL). |
| Source named by Layriz (Quellennachweis, OCR) | 610 | Um 1616. Goth. Cant. 1655. | The source of the melody as Layriz names it in his own source list (OCR). |
| Zahn tune for the settings link (2026-12-21) | 569 | 2050 (probable: opening read on the page and compared with t | The Zahn tune this melody is, with how sure and why (first line and the source the book names, opening notes where read); used for the settings links on tune pages. *check* = not used as a link yet. Empty = not tied. |
| Reworked from (Zahn no.) | 16 | 2293a | For a melody that is a reworking of another: the Zahn number of the older melody. |
| Note | 42 | not tied to a Zahn tune yet | Notes. |
| Zahn cites Layriz for this tune | 347 | yes | yes = Zahn names Layriz among the later sources of this tune. |
| Page found by | 610 | heading on the page (Munich's OCR, gaps read by eye; Claude  | How the page of the melody was found: archive.org's OCR of the heading, or the number read on the page image. |

### eisenach_1854_melodies.csv (98 rows)

From: Tunes_and_Texts_DATA_2026-12-31_v299.xlsx, sheet 'Eisenach 1854 melodies'.

| Column | Filled | Example | Meaning |
|---|---|---|---|
| Melody no. | 98 | 1 | Melody number as printed in the book. |
| First line (as printed) | 98 | Ach Gott und Herr | First line the melody is named after, as printed (small OCR corrections). |
| Printed page | 98 | 1 | Page of the hymn according to the register. |
| Scan page (link, 2026-12-22) | 98 | ▶ MDZ, p. 1 | Link to the page of the book in the scan of the Bavarian State Library, Munich (MDZ) that prints this melody (label = printed page). |
| Scan page (link, 2026-12-22) URL | 98 | https://www.digitale-sammlungen.de/en/view/bsb10525133?page= | Link carried by 'Scan page (link, 2026-12-22)' (as a URL). |
| Source year printed in the book | 98 | (1627.) 1682 | Composer and year of the source, as printed under each heading (a year in brackets is the book's own second or conjectural date). |
| Zahn tune for the settings link (2026-12-22) | 98 | 2051 (probable: first line, source year and opening read and | The Zahn tune this melody is, with how sure and why (first line and the source the book names, opening notes where read); used for the settings links on tune pages. *check* = not used as a link yet. Empty = not tied. |
| Note | 7 | Eisenach gives König 1738 as source; the melody has the late | Notes. |
| Page found by | 98 | heading on the page (Munich's OCR, gaps read by eye; Claude  | How the page of the melody was found: archive.org's OCR of the heading, or the number read on the page image. |

### tucher_1848_melodies.csv (471 rows)

From: Tunes_and_Texts_DATA_2026-12-31_v299.xlsx, sheet 'Tucher 1848 melodies'.

| Column | Filled | Example | Meaning |
|---|---|---|---|
| Melody no. | 471 | 1 | Melody number as printed in the book. |
| First line (as printed) | 471 | Da Jesus Christ geboren war | First line the melody is named after, as printed (small OCR corrections). |
| Printed page | 471 | 1 | Page of the hymn according to the register. |
| Scan page (link, 2026-12-22) | 471 | ▶ MDZ, p. 1 | Link to the page of the book in the scan of the Bavarian State Library, Munich (MDZ) that prints this melody (label = printed page). |
| Scan page (link, 2026-12-22) URL | 471 | https://www.digitale-sammlungen.de/en/view/bsb10524917?page= | Link carried by 'Scan page (link, 2026-12-22)' (as a URL). |
| Source named by Tucher (Nachweis, start of the note, OCR) | 468 | Mel. B. B. 3. 1566 | Beginning of Tucher's own note on where the melody comes from (OCR; B. B. = Bohemian Brethren). |
| Zahn tune for the settings link (2026-12-22) | 464 | 9 (probable: first line and Tucher's own source note; Zahn c | The Zahn tune this melody is, with how sure and why (first line and the source the book names, opening notes where read); used for the settings links on tune pages. *check* = not used as a link yet. Empty = not tied. |
| Note | 14 | Lauda anima mea, from Triller 1559; not found in Zahn | Notes. |
| Zahn cites Tucher for this tune | 317 | yes | yes = Zahn names Tucher 1848 among the later sources of this tune. |
| Page found by | 471 | heading on the page (Munich's OCR, gaps read by eye; Claude  | How the page of the melody was found: archive.org's OCR of the heading, or the number read on the page image. |

### schrader_1731_register.csv (1,158 rows)

From: Tunes_and_Texts_DATA_2026-12-31_v299.xlsx, sheet 'Schrader 1731 register'.

| Column | Filled | Example | Meaning |
|---|---|---|---|
| Register line | 1,158 | 1 | Position of the line in the book's first-line register. |
| First line (as in the register) | 1,158 | Ach Abba schenck' in Jes. | First line as the register prints it (cut short there). |
| Printed page | 1,158 | 254 | Page of the hymn according to the register. |
| Scan page (link, 2026-12-22) | 1,157 | ▶ archive.org, scan page 285 | Link to the page of the hymn in the archive.org scan of the book (label = scan page). Printed p. 486 is missing in the scan. |
| Scan page (link, 2026-12-22) URL | 1,157 | https://archive.org/details/schrader-vollstaendiges-gesang-b | Link carried by 'Scan page (link, 2026-12-22)' (as a URL). |
| Text ID | 838 | DE-00012 | Project text ID: DE-xxxxx German, DA-/NO-/SV-xxxx Scandinavian. |
| First line in our data | 838 | Ach, alles, was Himmel und Erde | First line of the German text the line was matched to. |
| Match | 1,158 | not in our data | probable = the first words agree with one German text here, or the hymn was read on its page; check = several texts begin so, or the wording differs (see Candidates); not in our data = no German text here begins so. In a check of 25 lines with a cut-short opening, 1 turned out to be a different hymn. |
| Candidates | 54 | DE-00057 Ach Gott, thu dich erbarmen der viel / DE-00058 Ach | German texts here that begin the same way, where the line is left open. |
| Note | 55 | no. 872: durch Christum, deinen Sohn (Claude 2026-12-22) | Notes. |

### koenig_1738_melodies.csv (723 rows)

From: Tunes_and_Texts_DATA_2026-12-31_v299.xlsx, sheet 'König 1738 melodies'.

| Column | Filled | Example | Meaning |
|---|---|---|---|
| Printed page | 723 | 1 | Page of the hymn according to the register. |
| Scan page (link, 2026-12-22) | 723 | ▶ MDZ, p. 1 | Link to the page of the book in the scan of the Bavarian State Library, Munich (MDZ) that prints this melody (label = printed page). |
| Scan page (link, 2026-12-22) URL | 723 | https://www.digitale-sammlungen.de/en/view/bsb10525209?page= | Link carried by 'Scan page (link, 2026-12-22)' (as a URL). |
| First line (as in Zahn) | 723 | Auf, auf, die rechte Zeit ist hier | First line of the tune as Zahn prints it; König may print the melody over another text. |
| Zahn cites König | 723 | Zahn's first source, with page | How Zahn names König 1738 for this tune: as its first source with a page, or among the later sources without one. |
| Zahn tune for the settings link (2026-12-22) | 723 | 706 (cited by Zahn, Claude 2026-12-22) | The Zahn tune this melody is, with how sure and why (first line and the source the book names, opening notes where read); used for the settings links on tune pages. *check* = not used as a link yet. Empty = not tied. |
| Note | 362 | note match 0.85 | Notes. |

### pontoppidan_1740_hymns.csv (550 rows)

From: Tunes_and_Texts_DATA_2026-12-31_v299.xlsx, sheet 'Pontoppidan 1740 hymns'.

| Column | Filled | Example | Meaning |
|---|---|---|---|
| No. | 550 | 1 | Melody number in Foltmar. |
| First line (1740) | 550 | Kom, hedningers Frelser sand | First line as in Pontoppidan's hymnal (1740). |
| Printed page | 550 | 1 | Page of the hymn according to the register. |
| Scan page (link, 2026-12-14) | 550 | ▶ archive.org, scan page 19 | Link to this row's page in a public-domain scan of the book (archive.org, nb.no or Google Books; label = scan page or printed page). Page rules in songbook_links.csv. |
| Scan page (link, 2026-12-14) URL | 550 | https://archive.org/details/pont_1740/page/n18/mode/1up | Link carried by 'Scan page (link, 2026-12-14)' (as a URL). |
| Original or translation | 550 | translation | original = written in Danish; translation = from another language. |
| Translated from (language) | 332 | German | Language of the original. |
| First line of the original | 329 | Nun komm der Heiden Heiland | First line of the text the hymn was translated from. |
| Origin: how sure | 550 | confirmed | confirmed / probable: how sure it is that the hymn is original or translated, and from what. |
| Author | 547 | Luther | Writer of the original; for a Danish original the Danish writer. |
| Danish translator | 332 | Hans Thomissøn | Who put the hymn into Danish; where unknown, the first known printing. |
| Name: how sure | 550 | confirmed | confirmed / probable / check / unknown, for the Danish writer or translator. |
| Melody heading | 446 | (continues tune of Hymn 1/2) | Melody the hymnal names for the hymn ('Mel.'), given with the full first line of the melody; empty = no melody named, so the hymn has its own. |
| Tune (name) | 550 | Kom, Hedningers Frelser sand | Name of the melody. |
| Tune (Zahn or Nordic no.) | 550 | Zahn 1174 | The tune the melody name stands for, by Zahn number or Nordic tune ID; by name only, the notes are not printed in the hymnal. |
| Tune: how sure | 550 | confirmed | How sure the tune is; open = not settled. |
| Notes compared | 550 | in Zahn | Whether the melody is one of Zahn's, or its opening was compared with Zahn's without a match. |
| Text ID | 550 | DA-0205 | Project text ID: DE-xxxxx German, DA-/NO-/SV-xxxx Scandinavian. |
| First line in our data | 550 | Kom Hedningers Frelser sand | First line of the German text the line was matched to. |
| Note | 142 | DATA called it a Danish original | Notes. |
| Origin named by (2026-12-26) | 296 | HM 2004 register; Malling VI–VII | The books that name the same origin for this hymn. |
| Tune in Breitendich 1764 | 550 | own melody, p. 1: Kom, Hedningers Frelser sand (Zahn 1174) | The tune that F. C. Breitendich's chorale book (1764), made for this hymnal, gives for the hymn: page, name and Zahn or Nordic number, read line by line from the headings of the book (2026-12-31). Hymns with a melody in the appendix have both. |
| Breitendich 1764: same tune? | 550 | same | Whether that is the tune named here from the hymnal of 1740: same; another; not compared (the two names could not be matched, and the notes have not been compared). |

### guldberg_1778_hymns.csv (438 rows)

From: Tunes_and_Texts_DATA_2026-12-31_v299.xlsx, sheet 'Guldberg 1778 hymns'.

| Column | Filled | Example | Meaning |
|---|---|---|---|
| No. | 438 | 1 | Melody number in Foltmar. |
| First line (register) | 438 | O store Gud! vi love dig | First line as in the hymnal's own register (1779 printing). |
| Printed page | 438 | 1 | Page of the hymn according to the register. |
| Scan page (link, 2026-12-22) | 438 | ▶ archive.org, scan page 16 | Link to the page of the book in the scan of the Bavarian State Library, Munich (MDZ) that prints this melody (label = printed page). |
| Scan page (link, 2026-12-22) URL | 438 | https://archive.org/details/guldberg-psalme-bog-1779-kb-1300 | Link carried by 'Scan page (link, 2026-12-22)' (as a URL). |
| Melody heading | 372 | Herre Jesu Christ! sand Menneske og Gud | Melody the hymnal names for the hymn ('Mel.'), given with the full first line of the melody; empty = no melody named, so the hymn has its own. |
| Second melody named | 2 | Naar vi i største Nøden staae | A second melody the heading offers ('eller'). |
| How the melody was read | 438 | none printed (seen on the page): its own melody | Whether the heading was read on the page or by computer from the scan's text; probable = hard to read. |
| Tune (Zahn or Nordic no.) | 381 | DK-T0122 | The tune the melody name stands for, by Zahn number or Nordic tune ID; by name only, the notes are not printed in the hymnal. |
| Basis of the tune | 381 | Foltmar 1785 (MS) no. 91?: «O store Gud vi love dig» | The melody book (or hymnal) whose name for the tune was used. |
| Text ID | 437 | NO-0195 | Project text ID: DE-xxxxx German, DA-/NO-/SV-xxxx Scandinavian. |
| First line in our data | 437 | O store Gud, vi love dig | First line of the German text the line was matched to. |
| Match | 438 | first line agrees | How the printed number matched the master (exact / letter added …). |
| Note | 158 | by Birgitte Boye (Skaar) | Notes. |

### kingo_1699_hymns.csv (303 rows)

From: Tunes_and_Texts_DATA_2026-12-31_v299.xlsx, sheet 'Kingo 1699 hymns'.

| Column | Filled | Example | Meaning |
|---|---|---|---|
| First line (register of the Gradual, 1699) | 300 | O Gud vi lofve dig, vi bekiende dig | First line as in the register of Kingo's Gradual (1699), slashes given as commas; empty for the three hymns that only the later editions have. |
| Page (Gradual 1699) | 300 | 1 | Page of the Gradual of 1699, which prints words and melody; the book has no hymn numbers. |
| Scan page, Gradual 1699 (link, 2026-12-22) | 300 | ▶ archive.org, scan page 20 | Link to that page of the Gradual on archive.org (scan of the Royal Danish Library). |
| Scan page, Gradual 1699 (link, 2026-12-22) URL | 300 | https://archive.org/details/gradual-en-ny-almindelig-kirke/p | Link carried by 'Scan page, Gradual 1699 (link, 2026-12-22)' (as a URL). |
| First words (register, 1778 edition) | 303 | O Gud vi love dig | First words as in the register of the 1778 edition of the hymnal (1833 reprint). |
| Page (1833 reprint) | 303 | 2 | Page in the 1833 reprint of the 1778 edition of Kingo's hymnal (words only). |
| Scan page, 1833 reprint (link, 2026-12-22) | 303 | ▶ archive.org, scan page 9 | Link to that page of the 1833 reprint on archive.org (scan of the Royal Danish Library). |
| Scan page, 1833 reprint (link, 2026-12-22) URL | 303 | https://archive.org/details/kingo-kirke-psalme-bog-1833-repr | Link carried by 'Scan page, 1833 reprint (link, 2026-12-22)' (as a URL). |
| Melody heading | 162 | Jesu søde Hukommelse | Melody the hymnal names for the hymn ('Mel.'), given with the full first line of the melody; empty = no melody named, so the hymn has its own. |
| Second melody named | 7 | Den Jesus havde sin | A second melody the heading offers ('eller'). |
| Tune (Zahn or Nordic no.) | 301 | DK-T0109 | The tune the melody name stands for, by Zahn number or Nordic tune ID; by name only, the notes are not printed in the hymnal. |
| Basis of the tune | 301 | Breitendich 1764 p. 218: «O Gud! vi love dig» | The melody book (or hymnal) whose name for the tune was used. |
| Text ID | 302 | DA-1555 | Project text ID: DE-xxxxx German, DA-/NO-/SV-xxxx Scandinavian. |
| First line in our data | 302 | O Gud wi loffue dig | First line of the German text the line was matched to. |
| Match | 303 | first line agrees | How the printed number matched the master (exact / letter added …). |
| Note | 12 | prose; replaced by the rhymed «O store Gud! vi love dig» in  | Notes. |
| Original or translation | 302 | translation | original = written in Danish or Norwegian; translation = from another language. |
| Translated from (language) | 149 | Latin | Language of the original. |
| First line of the original | 144 | Te Deum laudamus | First line of the text the hymn was translated from. |
| Origin: how sure | 302 | confirmed | confirmed / probable: how sure it is that the hymn is original or translated, and from what. |
| Author | 302 | unknown | Writer of the original; for a Danish original the Danish writer. |
| Danish translator | 149 | Claus Mortensen | Who put the hymn into Danish; where unknown, the first known printing. |
| Name: how sure | 302 | probable | confirmed / probable / check / unknown, for the Danish writer or translator. |
| Origin and name: who says so | 302 | Malling I–V | The books that name the origin and the writer or translator. |
| Tune (name) | 301 | O Gud! vi love dig | Name of the melody. |
| Tune: how sure | 302 | confirmed | How sure the tune is; open = not settled. |
| English translations of this text | 42 | Jesus, Savior, of Virgin born; Jesus Christ of a virgin born | First lines of the English translations made from this very text, as far as they are in the data. |
| Other number | 302 | not in Pontoppidan 1740 | Number or page of the same hymn in Kingo 1699 or Pontoppidan 1740. |

### landstad_1869_hymns.csv (634 rows)

From: Tunes_and_Texts_DATA_2026-12-31_v299.xlsx, sheet 'Landstad 1869 hymns'.

| Column | Filled | Example | Meaning |
|---|---|---|---|
| No. | 634 | 1 | Melody number in Foltmar. |
| First line | 634 | I Jesu Navn | First line as printed. |
| Writer and translator (hymnary, 1911 printing) | 565 | J. Frederiksen | Writers as hymnary.org credits the hymn in the 1911 printing of the same hymnal; empty where it names none. |
| Melody named in the heading | 493 | Hvad kan os komme til for Nød | Melody the heading names («Som: …», in the 1893 edition), spelled as in this list; empty where the hymn is printed with its own music or no heading could be read. |
| Hymn whose melody it is | 483 | 287 | Number of the hymn in the same book whose melody is meant. |
| Tune (Zahn no.) | 483 | 2029c | Zahn number of the tune, where one is known. |
| Basis of the tune | 485 | probable: Lindeman 1873 no. 143 «Nu bede vi den Hellig Aand» | The melody book (or hymnal) whose name for the tune was used. |
| Page (1893 edition) | 634 | 5 | Printed page in the edition with music of 1893, which keeps the hymn numbers of 1869. |
| Scan page, 1893 edition (link, 2026-12-22) | 634 | ▶ archive.org, scan page 26 | Link to that page on archive.org (scan of the Royal Danish Library). |
| Scan page, 1893 edition (link, 2026-12-22) URL | 634 | https://archive.org/details/landstads-kirkesalmebog-blix/pag | Link carried by 'Scan page, 1893 edition (link, 2026-12-22)' (as a URL). |
| Text ID | 634 | DA-0373 | Project text ID: DE-xxxxx German, DA-/NO-/SV-xxxx Scandinavian. |
| First line in our data | 634 | I Jesu navn Skal al vor | First line of the German text the line was matched to. |
| Match | 634 | first line agrees | How the printed number matched the master (exact / letter added …). |
| Note | 16 | page corrected (Claude 2026-12-23) | Notes. |
| Original or translation | 634 | original | original = written in Danish or Norwegian; translation = from another language. |
| Translated from (language) | 634 | Danish | Language of the original. |
| First line of the original | 270 | Kyrie, fons bonitatis, pater ingenite | First line of the text the hymn was translated from. |
| Origin: how sure | 634 | confirmed | confirmed / probable: how sure it is that the hymn is original or translated, and from what. |
| Author | 634 | Johan Friderichsen | Writer of the original; for a Danish original the Danish writer. |
| Danish translator | 259 | unknown | Who put the hymn into Danish; where unknown, the first known printing. |
| Reworked by | 62 | Magnus Brostrup Landstad | Who made the wording Landstad prints, where an older Danish or Norwegian text was changed. |
| Name: how sure | 634 | confirmed | confirmed / probable / check / unknown, for the Danish writer or translator. |
| Origin and name: who says so | 629 | register of poets 1893; Malling; Skaar; 1740 no. 30 | The books that name the origin and the writer or translator. |
| Tune (Zahn or Nordic no.) | 634 | DK-T0004 | The tune the melody name stands for, by Zahn number or Nordic tune ID; by name only, the notes are not printed in the hymnal. |
| Tune (name) | 634 | I Jesu Navn skal al vor Gierning skee | Name of the melody. |
| Tune: how sure | 634 | probable | How sure the tune is; open = not settled. |
| English translations of this text | 138 | In Jesus' name | First lines of the English translations made from this very text, as far as they are in the data. |
| Other number | 225 | Kingo 1699 p. 85; Pontoppidan 1740 no. 30 | Number or page of the same hymn in Kingo 1699 or Pontoppidan 1740. |
| Second melody printed for this hymn (1875, 1893) | 42 | NO-T0057 Jeg har af Hjertens Grund afsagt (L. M. Lindeman) | Another melody that Lindeman 1875 or the edition with music of 1893 prints for the same hymn, mostly one by L. M. Lindeman. |

### thomisson_1569_hymns.csv (268 rows)

From: Tunes_and_Texts_DATA_2026-12-31_v299.xlsx, sheet 'Thomissøn 1569 hymns'.

| Column | Filled | Example | Meaning |
|---|---|---|---|
| No. (part/hymn) | 268 | 1/1 | Part of the book and hymn within it, as the edition of the Danish Society for Language and Literature (DSL) counts them; the book itself starts numbering again in each part. |
| Leaf | 268 | 1r | Leaf of the book, front (r) or back (v). |
| Scan page, 1569 (link, 2026-12-22) | 268 | ▶ nb.no, scan page 61 | Link to that page in the scan of the original at the National Library of Norway (label = page count of its viewer, cover included). |
| Scan page, 1569 (link, 2026-12-22) URL | 268 | https://www.nb.no/items/URN:NBN:no-nb_digibok_2022070628002? | Link carried by 'Scan page, 1569 (link, 2026-12-22)' (as a URL). |
| First line (as printed 1569) | 266 | Kom Hedningers Frelser sand | First line in the spelling of 1569; slashes given as commas. |
| Heading (as printed 1569) | 266 | Om Christi Tilkommelse til Verden. I. Den Hymne/ Veni redemp | Heading of the hymn in the book. |
| Notes printed | 268 | yes | Whether the book prints a melody with the hymn. |
| Melody named in the heading (1569) | 52 | Jt lidet Barn saa lysteligt | Hymn whose melody the heading names, where the hymn has no notes of its own. |
| Text ID | 258 | DA-0205 | Project text ID: DE-xxxxx German, DA-/NO-/SV-xxxx Scandinavian. |
| First line in our data | 258 | Kom Hedningers Frelser sand | First line of the German text the line was matched to. |
| Match | 268 | first line agrees | How the printed number matched the master (exact / letter added …). |
| Note | 0 |  | Notes. |
| Opening of the printed melody (scale steps, 2026-12-23) | 174 | 1 1 0 3 2 1 2 1 | First notes of the one-voice melody as read on the scan, counted in steps of the scale from the first note (1 = first note, 2 = the next step up, 0 and minus numbers = below it); no accidentals or rhythm. Single notes may be misread; empty where it was not read yet. |
| Scan page of the melody (link, 2026-12-23) | 174 | ▶ nb.no, scan page 61 | Link to the page of the scan where the melody begins (it can be the page after the heading). |
| Scan page of the melody (link, 2026-12-23) URL | 174 | https://www.nb.no/items/URN:NBN:no-nb_digibok_2022070628002? | Link carried by 'Scan page of the melody (link, 2026-12-23)' (as a URL). |
| Zahn tune for the settings link (2026-12-23) | 103 | 1174 (probable: opening agrees; Zahn: Enchirid. Erfurt 1524. | Zahn number of the same melody and, in brackets, how sure the match is and why; empty where no safe match was found. |
| Note on the melody (2026-12-23) | 101 | no Zahn tune found with this opening | Remark on how the melody agrees with the Zahn tune, or that none was found. |

### landstad_1893_melodies.csv (190 rows)

From: Tunes_and_Texts_DATA_2026-12-31_v299.xlsx, sheet 'Landstad 1893 melodies'.

| Column | Filled | Example | Meaning |
|---|---|---|---|
| Melody no. | 190 | 1 | Melody number as printed in the book. |
| Hymn no. | 190 | 1 | Number of the hymn in the book; the melody number adds a or b where a hymn has two melodies. |
| First line | 190 | I Jesu Navn | First line as printed. |
| Source of the melody (as printed above it) | 188 | Kingos Gradual 1699 | Composer, book or date printed above the music in the edition of 1893 (spelling of names slightly normalized). |
| Opening as read (melody, no octaves) | 122 | Ab G F E E F G Ab Bb C | First notes of the melody as read on the scan, in note names without octaves; empty for the melodies by Lindeman and where it was not read. Single notes may be misread. |
| Printed page | 190 | 5 | Page of the hymn according to the register. |
| Scan page (link, 2026-12-23) | 190 | ▶ archive.org, scan page 26 | Link to that page on archive.org. |
| Scan page (link, 2026-12-23) URL | 190 | https://archive.org/details/landstads-kirkesalmebog-blix/pag | Link carried by 'Scan page (link, 2026-12-23)' (as a URL). |
| Zahn tune for the settings link (2026-12-23) | 94 | 8600c (probable: opening read on the page; the melody of Kyr | Zahn number of the same melody and, in brackets, how sure the match is and why; empty where no safe match was found. |
| Melody named in the heading | 35 | Guds Søn er kommen til os ned | Melody the heading names («Som: …», in the 1893 edition), spelled as in this list; empty where the hymn is printed with its own music or no heading could be read. |
| Page found by | 190 | the page image | How the page of the melody was found: archive.org's OCR of the heading, or the number read on the page image. |
| Note | 93 | no Zahn tune found | Notes. |

### cyber_hymnal_tunes.csv (349 rows)

From: Tunes_and_Texts_DATA_2026-12-31_v299.xlsx, sheet 'Cyber Hymnal tunes'.

| Column | Filled | Example | Meaning |
|---|---|---|---|
| Zahn no. | 349 | 37b | The Zahn melody. |
| View tune: Zahn no. | 349 | ▶ 37b (I, p. 15) | Link to the Zahn scan (archive.org) at the tune's page; "+n" = more numbers in the cell. |
| View tune: Zahn no. URL | 349 | https://archive.org/details/1508283124bsb11304498/page/15/mo | Link carried by 'View tune: Zahn no.' (as a URL). |
| Tune name (Cyber Hymnal) | 349 | Heiliger Geist | Name of the tune in the Cyber Hymnal (hymntime.com). |
| Credit (Cyber Hymnal) | 349 | Vollständige Psalmen (Bremen, Germany: 1639) | Composer or source as the MIDI file names it; not checked against Zahn. |
| MIDI file (Cyber Hymnal) | 349 | Heiliger_Geist.mid | Name of the MIDI file; the link goes to the file on hymntime.com. |
| MIDI file (Cyber Hymnal) URL | 349 | http://www.hymntime.com/tch/mid/h/e/i/l/Heiliger_Geist.mid | Link carried by 'MIDI file (Cyber Hymnal)' (as a URL). |
| Match | 349 | same opening | same opening = the notes agree with Zahn's opening; small differences = one or two steps differ; other form = the same tune in another form. |
| Steps that differ | 349 | 0 | How many steps from note to note differ within Zahn's opening. |
| Basis of the match | 349 | name known, meter (compared by program, judged by Claude, 20 | What agrees besides the notes (title, composer, source, year, meter), or "notes only". |
| MIDI file on this site | 345 | midi/heiliger_geist.mid | Copy of the file in the folder midi/ of the website; only files that the Cyber Hymnal marks as public domain. |

## Work logs (checks, ID changes)

### julian_ocr_check_2026_11_11.csv (1,688 rows)

From: Tunes_and_Texts_DATA_2026-12-31_v299.xlsx, sheet 'Julian OCR check 2026-11-11'.

| Column | Filled | Example | Meaning |
|---|---|---|---|
| EN ID | 1,688 | EN-00065 | English text (EN Texts). |
| English first line | 1,688 | The new-born Child this early morn | As on EN Texts. |
| DE ID (v19) | 1,688 | DE-00804 | German link before the pass (DATA v19). |
| German first line (v19) | 1,688 | Das neugeborne Kindelein, das allerliebste | Its first line. |
| Julian page | 1,688 | 1014 | Page of Julian (1907 ed.) the row was taken from. |
| Result of the pass | 1,688 | another German text fits the heading better — read | What the v20 pass found: heading matches / heading not matched / English line not found / no German heading found. |
| Heading above the English line (OCR) | 1,118 | Sohmiieke dich» o Liebe Saele. ./". FVnnoi. [iTo?^ OcmitHimi | German heading the pass found above the English line (raw OCR). |
| Better-matching German text (OCR heading) | 568 | DE-04637 Schmücke dich, o liebe Seele | A German text that matched the OCR heading better than the linked one, if any. |
| Cluster (rows on one heading, page) | 566 | check: 8 rows on this heading and page | Size of the group of rows attached to the same heading on the same page (large = an import error suspected). |
| v20 action | 160 | read in OCR: link kept | What that version did: confirmed / relinked to DE-… / new DE text / unlinked (not a translation of German) / TITLE; with Julian's page and the reason. |
| v21 action (2026-11-12) | 64 | cluster fixed (Spitta): → DE-07105 | What that version did: confirmed / relinked to DE-… / new DE text / unlinked (not a translation of German) / TITLE; with Julian's page and the reason. |
| v22 action (2026-11-12) | 201 | link confirmed | What that version did: confirmed / relinked to DE-… / new DE text / unlinked (not a translation of German) / TITLE; with Julian's page and the reason. |
| v23 action (2026-11-12) | 18 | link confirmed | What that version did: confirmed / relinked to DE-… / new DE text / unlinked (not a translation of German) / TITLE; with Julian's page and the reason. |
| v24 action (2026-11-12) | 197 | link confirmed | What that version did: confirmed / relinked to DE-… / new DE text / unlinked (not a translation of German) / TITLE; with Julian's page and the reason. |
| v25 action (2026-11-12) | 129 | link confirmed | What that version did: confirmed / relinked to DE-… / new DE text / unlinked (not a translation of German) / TITLE; with Julian's page and the reason. |
| v26 action (2026-11-12) | 219 | link confirmed | What that version did: confirmed / relinked to DE-… / new DE text / unlinked (not a translation of German) / TITLE; with Julian's page and the reason. |
| v27 action (2026-11-12) | 163 | link confirmed | What that version did: confirmed / relinked to DE-… / new DE text / unlinked (not a translation of German) / TITLE; with Julian's page and the reason. |
| v29 action (2026-11-12) | 104 | link confirmed | What that version did: confirmed / relinked to DE-… / new DE text / unlinked (not a translation of German) / TITLE; with Julian's page and the reason. |

### meter_check_2026_11_12.csv (332 rows)

From: Tunes_and_Texts_DATA_2026-12-31_v299.xlsx, sheet 'Meter check 2026-11-12'.

| Column | Filled | Example | Meaning |
|---|---|---|---|
| No. (1740) | 332 | 1 | 1740 hymn number. |
| Danish first line (1740) | 332 | Kom, hedningers Frelser sand | First line. |
| Zahn tune | 332 | 1174 | Zahn number of the tune printed. |
| Zahn tune URL | 332 | https://archive.org/details/1508283124bsb11304498/page/314/m | Link carried by 'Zahn tune' (as a URL). |
| Tune confidence | 332 | confirmed | Confidence of the hymn's tune link. |
| Syllables per line, stanza 1 (approx.) | 332 | 4.3.4.3.1.7.7 | Approximate syllables per printed line of stanza 1. |
| Stanza 1 syllables | 332 | 29 | Total syllables of stanza 1. |
| Zahn syllable pattern | 323 | 7.7.7.7 | Syllable pattern of the linked Zahn tune. |
| Tune syllables | 323 | 28 | Total syllables of that pattern. |
| Difference | 323 | 1 | Stanza total minus tune total; large = the tune link needs a look. |
| Verdict | 332 | fits | fits / close / fits (tune repeated) / does not fit — total syllables of stanza 1 against the tune's pattern (within 6% / 15%). |
| Recheck 2026-11-12 (Claude) | 49 | counting artefact: the transcribed stanza 1 runs on into lat | For the 46 'does not fit' rows: why the count was off (counting artefact / refrain / Reformation-era Danish) or REAL with the tune correction made; also notes tunes changed later. |

### data_issues.csv (17 rows)

From: Tunes_and_Texts_DATA_2026-12-31_v299.xlsx, sheet 'Data issues'.

| Column | Filled | Example | Meaning |
|---|---|---|---|
| Where | 17 | Comparison index | Source of the Danish text. |
| Issue | 17 | ELHB nos. 230 and 286 appear swapped: ELHB index says 230 =  | A problem found in a source or in our data. |
| Action | 13 | Check the 1918 book; fix the comparison index | What to do about it, or what was done. |

### scandinavian_id_changes.csv (175 rows)

From: Tunes_and_Texts_DATA_2026-12-31_v299.xlsx, sheet 'Scandinavian ID changes'.

| Column | Filled | Example | Meaning |
|---|---|---|---|
| Old ID (v2) | 175 | NO-0003 | ID before the change. |
| New ID (v3) | 175 | DA-0001 | ID now. |
| Why | 175 | Danish translation printed unrevised in Norwegian books | Reason for the suggestion. |

### en_id_changes.csv (26 rows)

From: Tunes_and_Texts_DATA_2026-12-31_v299.xlsx, sheet 'EN ID changes'.

| Column | Filled | Example | Meaning |
|---|---|---|---|
| Old EN ID (v13) | 26 | EN-05077 | EN ID before the merge. |
| New EN ID (v14) | 26 | EN-00475 | EN ID it was merged into. |
| Why | 26 | same English first line, same German source and translator — | Reason for the suggestion. |

### de_id_changes.csv (5 rows)

From: Tunes_and_Texts_DATA_2026-12-31_v299.xlsx, sheet 'DE ID changes'.

| Column | Filled | Example | Meaning |
|---|---|---|---|
| Old ID | 5 | DE-07098 | DE ID before the change. |
| New ID | 5 | DE-05236 | DE ID now. |
| Why | 5 | "Wenn wir in höchsten Nöten sein" (provisional) = Zahn's "Wa | Reason for the change. |



## persons.csv (core, added 2026-11-23)
Authority list: one row per identified author, translator or composer. **Person key** stable ID; **Preferred name** "Surname, Given"; **Name (display)**; **Born / Died** years (German National Library GND where it has the person, otherwise hymnological reference works); **Role**; **GND / GND URL / VIAF** authority-file IDs; **Texts (n) / Tunes (n)** and **Text IDs / Zahn nos.** the texts and tunes credited to the person; **Printed forms** the credits as printed in the sources that were merged into this person. 377 persons, about 83 % of author/composer credits; the rest stay as printed.

## text_guidance.csv (core, added 2026-11-23)
One row per text. **Place in family tree**: original (no original linked above it) or translation; **Original (top of tree)** the text at the top. **Original's own tune(s)**: Zahn tunes of the original that Zahn prints under the original itself (they first appeared with it). **Original's borrowed tune(s)**: tunes the original was sung to that Zahn prints under another text (an original with only "also sung to" tunes counts as borrowed). **Other melodies**: tunes linked to this text that the original does not have. **Copyright status (guidance)**: public domain (printed in a book before 1931, hymnary.org "Public Domain", or every credited person died by 1930) / likely public domain, life + 70 (every credited person died 1931–1955, no printing before 1931 found) / probably in copyright (hymnary.org © notice, or a credited person died 1956 or later or is living) / not known; **Copyright basis** the reason. Guidance from dates, not legal advice.

**First line before spell check (2026-11-23)** (scandinavian_texts, de_texts_added, zahn_texts): the first line before the 2026-11-23 spell/OCR check of German and Danish first lines; empty where nothing changed.

## outside_links.csv (core, added 2026-12-01)
One row per outside link. **Kind** person / text / tune; **ID** Person key, Text ID or Zahn no.; **Name or first line**; **Site** Wikidata, Wikipedia (language), IMSLP, CPDL, hymnary.org, Deutsche Biographie or Bach digital; **URL**. Persons are matched to Wikidata by their GND ID; texts by first line against Wikidata items of hymns and chorales (exact after spelling normalisation, or the start of the line where only one text matches), and English texts also by hymnary.org text ID; tunes by hymnary.org tune name. The other links are those on the Wikidata item. Built by build/outlinks.py from build/links/.

## cpdl_settings.csv (core, added 2026-12-01)
One row per CPDL page matched to one of our texts. **Text ID**, **First line**; **CPDL page** its title on cpdl.org; **Kind** *text page* (CPDL's page for the text, listing every setting) or *setting* (a score); **Composer**, **Catalogue no.** (SWV, BWV, BuxWV … where CPDL's title gives it); **URL**. Matched by first line (spelling normalised) against CPDL's list of 70,087 page titles of 2026-12-01: same line, or one is the start of the other where only one of our texts begins that way. A setting of a text may use another melody than ours. Built by build/links/cpdl_match.py and build/outlinks.py.

## bach_settings.csv (core, added 2026-12-01)
One row per chorale setting by J. S. Bach. **Zahn no.**; **BWV** (cantata/movement as 1.6; 147.6=147.10 where a movement is repeated; *deest* = not in BWV); **Chorale heading** text of the setting (stanza in brackets on the source); **Source** bach-chorales.com "Sortable Index of the Chorales by J.S. Bach", after the NBA III/2.1–2.2 commentaries. 536 settings of 292 tunes.

**Wikidata** (persons.csv, added 2026-12-01): the person's Wikidata item, matched by GND ID.

## settings_pages.csv (core, added 2026-12-14)
One row per page of a public-domain chorale book that prints a Zahn tune. **Zahn no.**; **Book and page** the book, its page or number and the heading as printed; **Note** *probable* where the tune is only probably the same; **URL** the page of the scan. Only books marked *Settings link? = yes* in data/sources/songbook_links.csv (public domain and music printed) are used; currently Thomissøn 1569, Breitendich 1764, Foltmar 1785 (manuscript), Kingo's Gradual 1699, the Swedish Koralpsalmboken 1697, König 1738, Haeffner 1820, Tucher 1848, Layriz 1849–55, Berggreen 1853, the Eisenach melody book 1854, Lindeman 1875, Landstad 1893 and Bielefeldt 1900. The tune is taken from the identification in each book's own table in data/sources/; melodies not identified, and ties marked *check*, are left out. The form of the melody in these books may differ from Zahn's. Built by build/settings_pages.py.
