# 2026-12-31 (v48): + "another form, says Zahn" (Master v39).
# 2026-12-31 (v47): + composer and older source from the same melody under another number (Master v38).
# 2026-12-31 (v46): + "Same melody as (whole melodies compared, 2026-12-31)" in zahn_tunes.csv (Master v37).
# 2026-12-31 (v45): + the two Breitendich columns of the Pontoppidan 1740 table (DATA v292).
# 2026-12-29 (v44): + zahn_whole_melodies.csv (DATA v289, Master v35).
# 2026-12-29 (v43): the check of the final notes, all volumes (DATA v288, Master v35).
# 2026-12-29 (v42): + the check of the final notes, vol. I (DATA v287, Master v34).
# 2026-12-28 (v41): + the MIDI files on this site (DATA v285, Master v33).
# 2026-12-28: also used for DATA v283, Master v32.
# 2026-12-28 (v40): + the Cyber Hymnal tunes (DATA v282, Master v31).
# 2026-12-28 (v39): + composers and translators in full (Master v30, DATA v281).
# 2026-12-28 (v38): + the two columns with the author's name in full (Zahn texts v34, DATA v280).
# 2026-12-27 (v34): + the check column of the Schütz openings (Master v24).
# 2026-12-27 (v33): + the translators per Baker 2024 beside the ELHB and TLH rows (DATA v273).
# 2026-12-26 (v32): + second melody of the Landstad hymns (DATA v265).
# 2026-12-24 (v30): + the Pontoppidan 1740 hymn table and two columns of the Scandinavian texts (DATA v262).
# 2026-12-23 (v28): + the two columns of Zahn texts v23.
# 2026-12-23 (v27): + the two author columns of Zahn texts v22; the meaning of 'Earliest own-tune year' made exact.
# 2026-12-23 (v26): + the melody columns of the Thomissøn 1569 table (DATA v231).
# 2026-12-23 (v25): + the Landstad 1893 melody table (DATA v230).
# 2026-12-22 (v24): + the Thomissøn 1569 hymn table (DATA v229).
# 2026-12-22 (v23): + the Landstad 1869 hymn table (DATA v228).
# 2026-12-22 (v22): + the Kingo 1699 hymn table (DATA v227).
# 2026-12-22 (v21): + the Guldberg 1778 hymn table (DATA v226).
# 2026-12-22 (v20): + the König 1738 melody table (DATA v224).
# 2026-12-22 (v19): + 'Incipit check (tune checker, owner)' (master v19) and the Schrader 1731 register (DATA v223).
# 2026-12-22 (v18): + the Schrader 1731 columns (DATA v222).
# 2026-12-22 (v17): + columns of the Lindeman 1875, Layriz 1849-55, Eisenach 1854 and Tucher 1848 melody tables (DATA v219-v221).
# 2026-12-17 (v16): adds zahn_tune_source_pages.csv. 2026-12-16 (v15): adds zahn_source_scans.csv. (v14): meanings for nordic_tunes.csv, nordic_names_for_zahn_tunes.csv and zahn_sources.csv (release 1.0 work), by file.
# 2026-12-16 (v13): + 'Hymn no. (Swedish hymnal 1695)', 'Zahn tune for the settings link (2026-12-16)' (koralpsalmboken_1697_melodies.csv, DATA v214).
# 2026-12-16 (v12): + 'Koralpsalmboken 1697, scan page (link, 2026-12-16)'.
# 2026-12-16 (v11): + 'Hauge 1863, scan page (link, 2026-12-16)'.
# 2026-12-16 (v10): + 'Landstad 1869 no., scan page (link, 2026-12-16)'.
# 2026-12-16 (v9): + meanings of the link columns added in DATA v204 (koraali.fi, scan pages of 2026-12-16).
# 2026-12-14 (v7): for DATA v195; + meanings of the columns added in v195 (Berggreen 1853, Bielefeldt 1900 and Haeffner 1820 page indexes, settings ties).
# 2026-12-14 (v6): for DATA v194 (Master v17, Zahn texts v18); old dictionary = the 2026-12-04 release's; + meanings of the columns added v99–v194 and of songbook_links.csv.
# 2026-11-20 (v4): as dictionary_v3, for DATA v90; + meanings of the 3 EZ21 columns.
"""2026-11-19: regenerate DATA_DICTIONARY.md for release 0.9 (2026-11-19) from the CSVs; meanings carried over from the 2026-11-13 dictionary
by file + column (then by column name alone), new columns described here. Usage: python ... <release dir> <old dictionary>"""
# 2026-12-26 (v31): + Kingo 1699 and Landstad 1869 hymn tables: origin, writer, tune, English (DATA v263).
import sys, json, re, csv, pandas as pd
REL, OLDD = sys.argv[1:3]
old=open(OLDD,encoding='utf-8').read().split('\n')
byfile={}; bycol={}; cur=None
for ln in old:
    m=re.match(r'#+ (?:sources/)?(\S+\.csv)',ln)
    if m: cur=m.group(1); continue
    m=re.match(r'\| (.+?) \| [\d,]+ \| .*? \| (.*) \|$',ln)
    if m and cur and m.group(1)!='Column':
        byfile[(cur,m.group(1))]=m.group(2); bycol.setdefault(m.group(1),m.group(2))
NEWM={'Opening: note lengths':'The note lengths, rests and bar lines of the opening, in the order of the notes in "Melodic incipit": B breve, 1 whole, 2 half, 4 quarter, 8, 16 and 32 shorter notes; a dot after the number = dotted note; t = note of a triplet; r before the number = rest; | = bar line; g = small ornament note; c = chant note without a fixed length. Small ornaments that are not in the list of notes are left out. Read on the scanned pages of Zahn.',
 'Lengths: confidence':'How the note lengths were read and how sure they are: by program with the doubtful places read by eye, or wholly by eye (Claude).',
 "Final note check (Zahn's page, 2026-12-29)":"Whether the final note was looked at on the scanned page of Zahn, and what stood there before (all volumes; empty where the program's reading of the whole melody agreed).",
 'Incipit check (note lengths, 2026-12-28)':'What the reading of the note lengths put right in the notes and key signatures, with the old values.',
"Incipit check (last openings, 2026-12-28)":'Check of the opening notes that the first program run left open: whether they were right or corrected, how they were read (by program or by eye on the scanned page of Zahn), and the notes and confidence as they stood before. Also notes on key signatures and page numbers put right.',
"Incipit check (note reader on Zahn's page, 2026-12-27)":'Check of the opening notes by a program that reads the notes on the scanned pages of Zahn: whether they were right or corrected, and the notes and confidence as they stood before. In 54 of 54 corrections taken at random the program was right when the page was read by eye.',
"Incipit check (Zahn's page and Schütz 1661, 2026-12-27)":'Check of the opening notes of the psalm tunes by Heinrich Schütz: whether they were right or corrected, how that was found (read again on Zahn’s page, or the same as the music of 1661), and the notes and confidence as they stood before.',
 'Translator per Baker 2024 (2026-12-27)':'Translator named for this hymn of the Evangelical Lutheran Hymn-Book (1912) or The Lutheran Hymnal (1941) in the hymn tables (App. 3.5 and 4.6) of Daniel George Baker, PhD thesis, University of Birmingham, 2024; as given there, with his marks ("*", "att.", "poss."). Letters in square brackets are missing in the thesis, where the cell is cut off; "..." = cut off and not certain. Not all of his names agree with the translator we give.',
 'Second melody printed for this hymn (1875, 1893)':'Another melody that Lindeman 1875 or the edition with music of 1893 prints for the same hymn, mostly one by L. M. Lindeman.',
 'Reworked by':'Who made the wording Landstad prints, where an older Danish or Norwegian text was changed.',
 'Origin and name: who says so':'The books that name the origin and the writer or translator.',
 'Origin named by (2026-12-26)':'The books that name the same origin for this hymn.',
 'English translations of this text':'First lines of the English translations made from this very text, as far as they are in the data.',
 'Other number':'Number or page of the same hymn in Kingo 1699 or Pontoppidan 1740.',
 'Pontoppidan 1740: writer or translator of the text there (2026-12-24)':"Who wrote or translated the hymn as it stands in Pontoppidan's hymnal of 1740, with the hymn number; where nobody is named, the first known printing. For a text whose newer form is Landstad's, this is the older writer.",
 'First line (1740)':"First line as in Pontoppidan's hymnal (1740).",
 'Translated from (language)':'Language of the original.',
 'First line of the original':'First line of the text the hymn was translated from.',
 'Origin: how sure':'confirmed / probable: how sure it is that the hymn is original or translated, and from what.',
 'Author':'Writer of the original; for a Danish original the Danish writer.',
 'Danish translator':'Who put the hymn into Danish; where unknown, the first known printing.',
 'Name: how sure':'confirmed / probable / check / unknown, for the Danish writer or translator.',
 'Tune (name)':'Name of the melody.',
 'Tune: how sure':'How sure the tune is; open = not settled.',
 'Tune in Breitendich 1764':'The tune that F. C. Breitendich\'s chorale book (1764), made for this hymnal, gives for the hymn: page, name and Zahn or Nordic number, read line by line from the headings of the book (2026-12-31). Hymns with a melody in the appendix have both.',
 'Breitendich 1764: same tune?':'Whether that is the tune named here from the hymnal of 1740: same; another; not compared (the two names could not be matched, and the notes have not been compared).',
 'Notes compared':"Whether the melody is one of Zahn's, or its opening was compared with Zahn's without a match.",
 'Original or translation':'original = written in Danish or Norwegian; translation = from another language.',
 'Printed in a dated book by (year, 2026-12-23)':'Year of a dated book that prints this text: the text is at latest from that year.','Printed in a dated book: which (2026-12-23)':'Where that is stated: the clause in Zahn\'s notes on a melody, or the page in Fischer.',
 'Text incipit (corrected)':'First line as the site shows it, where the printed one carries a label or lists two texts; empty = as printed. The reason stands in "Correction basis".','Also sung to (Zahn no., 2026-12-26)':'Zahn tune under which Zahn prints this text as a second text, although it is not in his register of first lines.',
 'Composer in full (2026-12-28)':'The composer with the name written out, where Zahn prints a shortened one (Mel. v. Beutler = Johann Gotthold Bernhard Beutler). A question mark means that Zahn is not sure. The printed form stays in the other composer columns.','Composer in full: basis (2026-12-28)':"Where the full name comes from: mostly Zahn's own list of composers (vol. V); names marked probable rest on less.",'Translator in full (2026-12-28)':'The translator (or writer) with the name written out, where the source prints a shortened one.','Translator in full: basis (2026-12-28)':'Where the full name comes from: hymnary.org, the printed abbreviation written out, or (marked probable) general knowledge.',
 'Author in full (2026-12-28)':'The writer with the name written out, where the source prints a shortened one (D. C. v. L. = Daniel Casper von Lohenstein). The printed form stays in the other author columns.','Author in full: basis (2026-12-28)':'Where the full name comes from: a book or website that names the writer of the same hymn, the printed abbreviation simply written out, or (marked probable) general knowledge.',
 'Author (corrected or added, 2026-12-23)':'Writer added from Fischer where Zahn prints none, or put right where he was misread or joined to a namesake; comes before the other author columns.','Author basis (2026-12-23)':'Where that writer comes from.',
 'Language':'Language of the text (Finnish; Icelandic; Faroese; Czech of the Tranoscius tradition; Slovak; Polish; Lithuanian; Greenlandic; Spanish).',
 'First line correction (QC3 2026-11-20)':'Corrected first line (QC #3: OCR damage in Zahn\'s register; the register spelling is kept in "Register spelling(s) if different").','First line correction basis (QC3)':'Basis for that correction.',
 'Relation':'How the text relates to its source, or how the text relates to the tune.',
 'German first line (our list)':'First line of the linked German text, as in our German lists.',
 'Original title (as named in the source)':'The German original as the source names it (virsikirja.fi for Finnish).',
 'Candidates / note':'For unidentified rows: the credited author\'s German texts in our lists, as candidates.',
 'Author / translator credit (as in the source)':'Author and translator credit as printed or given by the source.',
 'Via Swedish (FI)':'For Finnish: the Swedish translation the Finnish one was made from, if the source says so.',
 'First translation into this language':'Who first translated it into this language, and when (as the source gives it).',
 'Into the hymnal (year)':'Year the text entered the Finnish hymnal.',
 'Melody note (as printed)':'The hymnal\'s melody note, as printed (Finnish).',
 'Melody note: meaning (Claude)':'What the melody note says, in English (folk variant, Swedish psalmbook melody, composer + year…).',
 'Vanha virsikirja 1701 no.':'Number in the old Finnish hymnal (Vanha virsikirja, 1701).',
 '1701 first line (Väinölä stanza index)':'First line in the 1701 hymnal, from Väinölä\'s stanza index.',
 '1701 match':'How sure the 1701 identification is.',
 'German original (via CS, for SK)':'For Slovak texts: the German original reached through the Czech text.',
 'Basis':'What the German link rests on.',
 'Text ID(s)':'Our text ID(s) for this hymnal appearance.','Hymnal':'Hymnal.','Number':'Hymn number in that hymnal.',
 'Authors':'Author credit as given by the hymnal.','Variant family (chosen by incipit)':'All a/b/c forms of one melody, when they fit equally.',
 'Evidence':'The evidence the link rests on.','Status':'confirmed / probable / check / structural (see top of page).'}
NEWM.update({'Copyright (hymnary, 2026-11-14)':'Copyright note hymnary.org gives for the text.',
 'Original language (QC2 r7, owner 2026-11-19)':'Original language when it is not German (e.g. Latin), as decided in QC #2 round 7.',
 'Troens rare Klenodie 1894 (QC 2026-11-13)':'Where the text is in Troens rare Klenodie (1894 ed.), and what that check found.',
 'Author/translator (from Troens rare Klenodie)':'Author/translator credit taken from Troens rare Klenodie.',
 'Author (hymnary, 2026-11-14)':'Author, from hymnary.org or (where noted) another source.','Author source (hymnary, 2026-11-14)':'Where that author comes from.',
 'Date (first known)':'Earliest known date of the text.','Date source':'Where that date comes from.',
 'hymnary German text page':'hymnary.org page of the German text, if there is one.',
 'Author (hymnary German page, QC2 r4)':'Author on that hymnary.org German page (QC #2 round 4).',
 'Author (Carver post, QC2 r5)':'Author named in Carver\'s Hymnoglypt post (QC #2 round 5).','Author check (QC2 r5)':'How the author was checked.',
 'Author basis (Carver post, QC2 r5)':'Basis for the author taken from Carver\'s post.',
 'First line, fuller form (Carver post, QC2 r5)':'Longer form of the first line as Carver gives it.',
 'Composer fill recheck (QC2 2026-11-14)':'Re-reading of the composer fill against Zahn\'s composer list (QC #2, B04): kept, marked (?) or removed, with the reason.',
 'Incipit correction (QC2 r3 2026-11-14)':'Correction to the opening notes from the scan (QC #2 round 3).',
 'Page correction (QC2 r4 2026-11-15)':'Correction to the Zahn page (QC #2 round 4).',
 'Incipit correction (QC2 r4 owner 2026-11-16)':'Correction to the opening notes, checked by the owner on the scan.',
 'Incipit correction (QC2 r5 owner 2026-11-16)':'Correction to the opening notes, checked by the owner on the scan.',
 'Incipit correction (QC2 r6 owner 2026-11-16)':'Correction to the opening notes, checked by the owner on the scan.',
 'Author note (QC2 2026-11-14)':'Note on the author attribution (QC #2).',
 'First line correction (QC2 r4 2026-11-15)':'Corrected first line (QC #2 round 4).','First line correction basis':'Basis for that correction.',
 'First line correction (QC2 r5 2026-11-16)':'Corrected first line (QC #2 round 5).','First line correction basis (QC2 r5)':'Basis for that correction.',
 'Column':'Column of the printed page.','TrK ID':'Our ID for the hymn in Troens rare Klenodie.',
 'Hymn no. (1894 ed.)':'Hymn number in the 1894 edition.','Hymn no. basis':'How that number was found.','Part':'Part of the book.',
 'Scan (Project Runeberg)':'Link to the page scan on Project Runeberg.','First line (register, OCR)':'First line as in the register (OCR).',
 'First line (on the page, OCR)':'First line as printed on the page (OCR).','Melody (OCR)':'Melody line as printed (OCR).',
 'Register-to-page match score':'How well the register line matches the page line (0–1).',
 'Texts in this database (QC 2026-11-13)':'Our Danish/Norwegian text IDs for this hymn.'})
NEWM.update({'EZ21 (Evangelický zpěvník 2021): no. / first line':'Number and first line (modern form) of the same Czech text in the Evangelický zpěvník 2021 (EZ21), if it is there.',
 'EZ21 credits (words | music)':'Words and music credits EZ21 gives for that hymn (as printed in its OpenLP export).',
 'EZ21 check (2026-11-20)':'What the EZ21 credit says about our German link: agrees / identifies the original / possible / different song.'})

NEWM.update({
 'Year (2026-12-09)':'Earliest known year of the text (2026-12-09 dating pass; later passes v186–v190 filled the last gaps).',
 'Year kind (2026-12-09)':'What that year is: printed in (a dated book), written, author\'s death year (latest possible), mentioned in (a source), printed by, etc.',
 'Year source (2026-12-09)':'The book, register or page the year comes from.',
 'Fischer, Kirchenlieder-Lexicon (2026-12-10)':'Entry in A. F. W. Fischer, Kirchenlieder-Lexicon (1878–79): author, first printing as Fischer gives them (OCR, read 2026-12-10/12).',
 'Writer check (2026-12-10)':'How our author credit compares with Fischer and the other sources: agrees / differs / added.',
 'Fischer–Tümpel (2026-12-10)':'Where the text is in Fischer–Tümpel, Das deutsche evangelische Kirchenlied des 17. Jahrhunderts (vol., no.).',
 'Fischer–Tümpel match (2026-12-10)':'How sure that match is: confirmed / probable / check / rejected (re-read 2026-12-12).',
 'Wackernagel (2026-12-11)':'Where the text is in Wackernagel, Das deutsche Kirchenlied (vol., no.).',
 'Wackernagel match (2026-12-11)':'How sure that match is: confirmed / probable / check / rejected (re-read 2026-12-12).',
 'Koch 3rd ed. (2026-12-11)':'Mention in E. E. Koch, Geschichte des Kirchenlieds, 3rd ed. (vol., page).',
 'König 1738 (2026-12-11)':'Number in J. B. König, Harmonischer Liederschatz (1738), and the melody König gives.',
 'Melody read (virsikirja.fi, 2026-12-08)':'The melody as virsikirja.fi names it for the Finnish hymn.',
 'Swedish 1695 counterpart (2026-12-09)':'The Swedish 1695 hymn the Finnish text corresponds to (our SV- ID and number).',
 '1701 / 1886 pair (2026-12-09)':'The same hymn in the Finnish 1701 and 1886 hymnals (our IDs).',
 'Hallio 1936 (2026-12-11)':'What Hallio, Virsikirjamme virret (1936) says of the hymn\'s origin.',
 'Tune resolved (index v2 / Zahn, 2026-12-09)':'The melody of this appearance resolved through the Nordic tune index (v2) to a Zahn number or a Nordic tune ID, or (2026-12-24) through the melody credit, the tie already held for the same hymn in the same book, or the tune name in the tune books read. Where two melodies are named, 1: and 2: keep their order.',
 'Author (Danish originals recheck 2026-12-08)':'Author after the 2026-12-08 recheck of the "Danish original" rows.',
 'Origin evidence (Danish originals recheck 2026-12-08)':'What that recheck rests on (hymnal registers, salmehistorie, web sources).',
 'DDS 2002: author, year (2026-12-09)':'Author and year as Den Danske Salmebog (2002) credits them.',
 'Högmarck 1736 (2026-12-09)':'What Högmarck, Psalmopoeographia (1736), says of the Swedish hymn and its author.',
 'Nordic tune(s) (index v2, 2026-12-09)':'The hymn\'s melody or melodies in the Nordic tune index (v2): Zahn number or Nordic tune ID.',
 '1695 / 1819 pair (2026-12-09)':'The same hymn in the Swedish 1695 and 1819 hymnals (our IDs).',
 'Malling, Dansk Salmehistorie (2026-12-09)':'What Malling, Dansk Salmehistorie, says of the hymn (author, source, year).',
 'Skaar, Norsk Salmehistorie (2026-12-09)':'What Skaar, Norsk Salmehistorie (1879–80), says of the hymn.',
 'Hauge 1863 (2026-12-09)':'Number in Hauge\'s hymnal (1863).',
 'HCH 1927 (Hymnal for Church and Home) (2026-12-09)':'Number in the Danish-American Hymnal for Church and Home (1927), and its English text.',
 'GGG 2nd ed. (2026-12-09)':'Number in Gamle og nye Psalmer / GGG 2nd edition (the Norwegian-American hymnal), with its melody.',
 'koralbogen.dk melodies (2026-12-09)':'The melody or melodies koralbogen.dk gives for the hymn.',
 'Bielefeldt 1900 melodies (Psalmebog for Kirke og Hjem) (2026-12-10)':'Melody number(s) in Bielefeldt, Melodier til Psalmebog for Kirke og Hjem (1900).',
 'Thomissøn 1569 (2026-12-10)':'Where the hymn is in Hans Thomissøn\'s Den danske Psalmebog (1569).',
 'Jespersen 1573 (2026-12-10)':'Where the hymn is in Niels Jespersen\'s Graduale (1573).',
 'Beckman 1845 (2026-12-11)':'What Beckman, Försök till svensk psalmhistoria (1845), says of the Swedish hymn.',
 'Haeffner 1820 melody (2026-12-11)':'Melody number in Haeffner, Svensk Choral-Bok (1820), and its tie to Zahn.',
 'Den Danske Salmebog 1953 (2026-12-14)':'Number in Den Danske Salmebog (1953) (in copyright: a reference only).',
 'Note (2026-12-08)':'Note from the 2026-12-08 check.',
 'Scan check (2026-12-08)':'What the 2026-12-08 check of the page scan found (page, number, first line, Mel.).',
 'Scan page (link, 2026-12-14)':'Link to this row\'s page in a public-domain scan of the book (archive.org, nb.no or Google Books; label = scan page or printed page). Page rules in songbook_links.csv.',
 'Zahn no._Original':'Zahn number as in the master file (with a/b/c variant).',
 'Book ID':'Our ID for the book: language code + number.','Book (as in our data)':'Short name of the book as our tables use it.',
 'Full title':'Full title of the book.','Year':'Year of the edition.','Lang':'Language.','Kind':'hymnal / chorale book / melody book / reference.',
 'Music printed':'What music the book prints: SATB, melody + bass, melodies, words only.',
 'Rows in DATA v190':'How many rows of our database refer to the book.',
 'Public domain (US)':'yes = published before 1931 (owner decisions noted).',
 'Scan host':'Where the scan we link to is hosted.','Scan ID / code':'The scan\'s ID at that host (archive.org identifier, hymnary code, nb.no URN…).',
 'Link by':'What a page link is built from: hymn number, printed page, scan page.',
 'Link template':'URL pattern, with {no} / {page} / {leaf} to fill in.',
 'Example link':'One link built from the template.','Link tested':'yes = the example was opened and shows the right page.',
 'Status':'confirmed / probable / check / structural (see top of page); in songbook_links.csv: how far the page links are.',
 'Settings link?':'yes = public domain and prints music, so tune pages may link to its settings; in-copyright books are appearance links only.',
 'Notes':'Notes.',
 'Sort key':'Zahn number without its a/b/c letter, for sorting.'})
NEWM.update({'Berggreen 1853 heading (2026-12-14)':'The heading over this melody number in Berggreen\'s four-voice Melodier, 1st ed. (1853), read on the archive.org page image; the 1853 numbers are those of the 10th ed.',
 'Zahn tune for the settings link (2026-12-14)':'The Zahn tune this melody is, with how sure (always *probable* so far) and why; tune pages link to this page of the scan as a public-domain setting. Empty = not tied to a Zahn tune.',
 'Haeffner 1820 scan page (link, 2026-12-14)':'Link to the page of Haeffner\'s Svensk Choralbok (1820) that prints the melody this text is sung to (archive.org; label = scan page).',
 'Page index (2026-12-14, v195)':'How far the page index of this book is (DATA v195): done, or the page rule tested so far.',
 'Melody no.':'Melody number as printed in the book.','Name (as printed)':'Name of the melody as printed.',
 'Composer (as printed; none = old melody or composer unknown)':'Composer as printed over the melody; empty = old melody or composer not named.',
 'Other names printed for this no. (italics)':'Other hymns printed (in italics) as sung to this melody.',
 'Index link (Nordic tune index v3)':'The Nordic tune index ID or Zahn no. the melody name was linked to on 2026-12-10 (probable: by name).',
 'Page found by':'How the page of the melody was found: archive.org\'s OCR of the heading, or the number read on the page image.',
 'Psalms of 1819 sung to it':'Numbers of the psalms of the Swedish hymnal of 1819 that Haeffner sets to this melody (its own psalm and those marked «se N»).',
 'Printed page':'Page number as printed in the book.','Hymn (heading over the notes, as printed)':'The hymn whose first stanza stands under the notes, as printed (spelling of 1699).','Breitendich 1764 melody heading (same name)':'The Breitendich 1764 melody of the same name, whose identification gives the Zahn tune.',
 'Printed page':'Page number as printed in the book.','Hymn (heading over the notes, as printed)':'The hymn whose first stanza stands under the notes, as printed (spelling of 1699).','Breitendich 1764 melody heading (same name)':'The Breitendich 1764 melody of the same name, whose identification gives the Zahn tune.',
 'koraali.fi 1886 (link, 2026-12-16)':'Link to this hymn\'s full text in the Finnish hymnal of 1886 on koraali.fi, by hymn number (label = number).',
 'koraali.fi 1701 (link, 2026-12-16)':'Link to this hymn\'s full text in the old Finnish hymnal (1701) on koraali.fi, by hymn number.',
 'koraali.fi check (2026-12-16)':'Where koraali.fi\'s first line for that number differs much from ours: often another form of the hymn; else check the number.',
 'Landstad 1869 no., scan page (link, 2026-12-16)':'Link to the hymn (by its number in Landstad\'s Kirkesalmebog, 1869 numbering) in the HathiTrust scan of the Bergen 1899 printing (label = scan image).',
 'Hauge 1863, scan page (link, 2026-12-16)':'Link to the hymn\'s first page in the HathiTrust scan of Andreas Hauge\'s Psalmebog til Kirke- og Huus-Andagt (Skien 1863), found by first line (label = scan image).',
 'Hymn no. (Swedish hymnal 1695)':'Number of the hymn in the Swedish hymnal of 1695 (and in the 1697 melody edition).',
 'Zahn tune for the settings link (2026-12-16)':'Zahn tune tied to the melody printed with the hymn, with the grounds (probable: by text); used for the tune page\'s settings links.',
 'Koralpsalmboken 1697, scan page (link, 2026-12-16)':'Link to the hymn\'s page in the 1697 melody edition of the Swedish hymnal (Koralpsalmboken, archive.org), found through its register by first line (label = scan page).',
 'Scan page (link, 2026-12-16)':'Link to this row\'s page in a public-domain scan of the hymnal (HathiTrust: label = scan image; archive.org: label = scan page). Page rules in songbook_links.csv.',
 'Scan page (link, 2026-12-21)':'Link to the page of the book in the scan of the Bavarian State Library, Munich (MDZ) that prints this melody (label = printed page, or scan image where the label says scan).',
 'Scan page (link, 2026-12-22)':'Link to the page of the book in the scan of the Bavarian State Library, Munich (MDZ) that prints this melody (label = printed page).',
 'Zahn tune for the settings link (2026-12-21)':"The Zahn tune this melody is, with how sure and why (first line and the source the book names, opening notes where read); used for the settings links on tune pages. *check* = not used as a link yet. Empty = not tied.",
 'Zahn tune for the settings link (2026-12-22)':"The Zahn tune this melody is, with how sure and why (first line and the source the book names, opening notes where read); used for the settings links on tune pages. *check* = not used as a link yet. Empty = not tied.",
 'Hefte':'Part (Hefte 1 or 2) of the book.','Landstad hymns (Salme nos., as headed)':'Hymns of Landstad\'s hymnal the book gives to this melody, by number, as in the heading.',
 "Zahn's pencil count":'Running count pencilled in this copy, which came from Zahn\'s collection (1–88 = the German melodies he counted, vol. 6, p. 524).',
 "German melody name pencilled in Zahn's copy":'Name of the German melody pencilled beside it in the same copy.',
 'Volume':'Volume of the book.','First line (modern spelling)':'First line the melody is named after, in modern spelling.','First line (as printed)':'First line the melody is named after, as printed (small OCR corrections).',
 'Source named by Layriz (Quellennachweis, OCR)':'The source of the melody as Layriz names it in his own source list (OCR).','Reworked from (Zahn no.)':'For a melody that is a reworking of another: the Zahn number of the older melody.',
 'Hymn no.':'Number of the hymn in the book; the melody number adds a or b where a hymn has two melodies.','Source of the melody (as printed above it)':'Composer, book or date printed above the music in the edition of 1893 (spelling of names slightly normalized).','Opening of the printed melody (scale steps, 2026-12-23)':'First notes of the one-voice melody as read on the scan, counted in steps of the scale from the first note (1 = first note, 2 = the next step up, 0 and minus numbers = below it); no accidentals or rhythm. Single notes may be misread; empty where it was not read yet.','Scan page of the melody (link, 2026-12-23)':'Link to the page of the scan where the melody begins (it can be the page after the heading).','Note on the melody (2026-12-23)':'Remark on how the melody agrees with the Zahn tune, or that none was found.','Opening as read (melody, no octaves)':'First notes of the melody as read on the scan, in note names without octaves; empty for the melodies by Lindeman and where it was not read. Single notes may be misread.','Scan page (link, 2026-12-23)':'Link to that page on archive.org.','Zahn tune for the settings link (2026-12-23)':'Zahn number of the same melody and, in brackets, how sure the match is and why; empty where no safe match was found.','No. (part/hymn)':'Part of the book and hymn within it, as the edition of the Danish Society for Language and Literature (DSL) counts them; the book itself starts numbering again in each part.','Leaf':'Leaf of the book, front (r) or back (v).','Scan page, 1569 (link, 2026-12-22)':'Link to that page in the scan of the original at the National Library of Norway (label = page count of its viewer, cover included).','First line (as printed 1569)':'First line in the spelling of 1569; slashes given as commas.','Heading (as printed 1569)':'Heading of the hymn in the book.','Notes printed':'Whether the book prints a melody with the hymn.','Melody named in the heading (1569)':'Hymn whose melody the heading names, where the hymn has no notes of its own.', 'Tune (Zahn no.)':'Zahn number of the tune, where one is known.','Writer and translator (hymnary, 1911 printing)':'Writers as hymnary.org credits the hymn in the 1911 printing of the same hymnal; empty where it names none.','Melody named in the heading':'Melody the heading names («Som: …», in the 1893 edition), spelled as in this list; empty where the hymn is printed with its own music or no heading could be read.','Hymn whose melody it is':'Number of the hymn in the same book whose melody is meant.','Page (1893 edition)':'Printed page in the edition with music of 1893, which keeps the hymn numbers of 1869.','Scan page, 1893 edition (link, 2026-12-22)':'Link to that page on archive.org (scan of the Royal Danish Library).',
 'First line (register of the Gradual, 1699)':'First line as in the register of Kingo\'s Gradual (1699), slashes given as commas; empty for the three hymns that only the later editions have.','Scan page, Gradual 1699 (link, 2026-12-22)':'Link to that page of the Gradual on archive.org (scan of the Royal Danish Library).','Scan page, 1833 reprint (link, 2026-12-22)':'Link to that page of the 1833 reprint on archive.org (scan of the Royal Danish Library).','Page (Gradual 1699)':'Page of the Gradual of 1699, which prints words and melody; the book has no hymn numbers.','First words (register, 1778 edition)':'First words as in the register of the 1778 edition of the hymnal (1833 reprint).','Page (1833 reprint)':'Page in the 1833 reprint of the 1778 edition of Kingo\'s hymnal (words only).',
 'First line (register)':'First line as in the hymnal\'s own register (1779 printing).','Melody heading':'Melody the hymnal names for the hymn (\'Mel.\'), given with the full first line of the melody; empty = no melody named, so the hymn has its own.','Second melody named':'A second melody the heading offers (\'eller\').','How the melody was read':'Whether the heading was read on the page or by computer from the scan\'s text; probable = hard to read.','Tune (Zahn or Nordic no.)':'The tune the melody name stands for, by Zahn number or Nordic tune ID; by name only, the notes are not printed in the hymnal.','Basis of the tune':'The melody book (or hymnal) whose name for the tune was used.',
 'Zahn cites König':'How Zahn names König 1738 for this tune: as its first source with a page, or among the later sources without one.','First line (as in Zahn)':'First line of the tune as Zahn prints it; König may print the melody over another text.',
 'Zahn cites Layriz for this tune':'yes = Zahn names Layriz among the later sources of this tune.','Zahn cites Tucher for this tune':'yes = Zahn names Tucher 1848 among the later sources of this tune.',
 'Source year printed in the book':'Composer and year of the source, as printed under each heading (a year in brackets is the book\'s own second or conjectural date).',
 'Source named by Tucher (Nachweis, start of the note, OCR)':'Beginning of Tucher\'s own note on where the melody comes from (OCR; B. B. = Bohemian Brethren).',
 'Schrader 1731 (2026-12-22)':'The hymn in J. H. Schrader, Vollständiges Gesang-Buch (Tondern 1731). Where it was read on the page: number, page, first line as printed and the melody named over it. Otherwise the page given by the book\'s first-line register; the match then rests on the first words only (probable).',
 'Incipit check (tune checker, owner)':'The opening notes checked by the owner, who played them from the Zahn scan on a keyboard: verified, corrected or completed; with the date, the earlier confidence and the notes as they were before.',
 'Register line':'Position of the line in the book\'s first-line register.',
 'First line (as in the register)':'First line as the register prints it (cut short there).',
 'Printed page':'Page of the hymn according to the register.',
 'First line in our data':'First line of the German text the line was matched to.',
 'Schrader 1731, scan page (link, 2026-12-22)':'Link to the hymn\'s page in the archive.org scan of Schrader\'s hymnal of 1731 (label = scan page).',
 'German original in Schrader 1731, scan page (link, 2026-12-22)':'Link to the page of Schrader\'s hymnal of 1731 that prints the German original of this text (archive.org; label = scan page). Brorson used this hymnal.',
 'Texts in this database sung to it':'Our Swedish text IDs sung to this melody.'})
GROUPS=[('Core tables (the database proper)','core'),('Source tables (one per source read)','sources'),('Work logs (checks, ID changes)','work')]
M=json.load(open(f'{REL}/manifest.json'))
out=['# Data dictionary — Tunes and Texts: Lutheran Hymns in German, Scandinavian and English, release 0.9 (provisional, under review)','',
 'Generated 2026-12-22 from the 0.9 CSV export (DATA v223, Zahn tune master v19, Zahn texts and links v20; columns trimmed per SOURCE_AUDIT.csv are not listed). One section per CSV file: every column, how many rows have a value, an example, and what it means. Columns ending in **URL** hold the link that the spreadsheet cell to their left carried (Zahn scan, hymnary.org page, Julian page, source scan).','',
 '**IDs:** tunes = Zahn no. (with a/b/c variant); texts = DE-/DA-/NO-/SV-/FI-/CS-/SK-/PL-/ES- + number (DE-00001–05897 from Zahn\'s register, higher DE numbers added by us — provisional unless a source is given); English = EN-xxxxx; sources = vol. VI bibliography numbers.',
 '**Status words:** confirmed (checked against the source or two agreeing sources) / probable / check (needs a look) / structural (implied by another link).',
 '**Evidence tags in \'DE link basis\' (Julian rows, DATA v24 on):** PR printed page (certain) · SC Julian\'s scanned text, IMSLP copy (probable) · JV Julian 1907 scanned text, archive.org (probable) · KN Claude\'s judgement only (probable).',
 '**Anonymisation:** the project owner\'s review columns are headed "Owner\'s review …"; notes say "owner".',
 '**REJECTED links** are kept, never deleted: Status \'REJECTED (who, date: why) | was: …\'. **DUPLICATE** German texts are kept and name the text that replaces them.','']
FILEM={}
for c,m in {'Earliest own-tune year':"Year of the earliest of its own melodies; for a text without a melody of its own ('Own tunes (n)' = 0), of the earliest melody it was also sung to, which says nothing about the age of the text.",'Earliest own tune (Zahn no.)':'That melody.','Earliest own-tune source':'Its source.'}.items(): FILEM[('zahn_texts.csv',c)]=m
for c,m in {'Tune ID':'Permanent ID of a Nordic melody that is not a Zahn melody: DK-T Danish, NO-T Norwegian, SV-T Swedish, FI-T Finnish (IS-T, FO-T reserved) + number.',
 'Name':'The name the melody goes by (usually the first line of the hymn it belongs to), as in the earliest tune book that prints it; for melodies seeded from Den Danske Salmebog 2002 credits, "composer year — hymn".',
 'Other names (as printed)':'Other names of the melody as the sources print them, separated by " | " (OCR spellings included; the website shows only the clean ones).',
 'Tradition':'Tradition of the melody as the source states it (Danish, Norwegian, Swedish, Finnish, Faroese).',
 'Earliest source in our files':'The earliest tune book or hymnal in our files that has the melody, with page or number.',
 'All sources':'Every tune book or melody list in our files that has the melody.',
 'Origin / composer (as the sources say)':'Composer or origin, as the sources give it.',
 'Opening notes read':'Opening notes read from a tune book page, with the book and number (pitches only).',
 'Compared with Zahn':'Whether the melody has been compared with Zahn\'s melodies: "not compared with Zahn (notes not read)" means only that nobody has compared the notes yet.',
 'Possible Zahn tune (unconfirmed)':'A Zahn melody it may be, not confirmed.',
 'Same name elsewhere (not merged)':'Other melodies with the same name that were not merged with this one (a shared name alone is not a merge).',
 'Status':'How and when the entry was made (seed round and source).'}.items(): FILEM[('nordic_tunes.csv',c)]=m
for c,m in {'Scan page (link, 2026-12-22)':'Link to the page of the hymn in the archive.org scan of the book (label = scan page). Printed p. 486 is missing in the scan.',
 'Match':'probable = the first words agree with one German text here, or the hymn was read on its page; check = several texts begin so, or the wording differs (see Candidates); not in our data = no German text here begins so. In a check of 25 lines with a cut-short opening, 1 turned out to be a different hymn.',
 'Candidates':'German texts here that begin the same way, where the line is left open.'}.items(): FILEM[('schrader_1731_register.csv',c)]=m
for c,m in {'Zahn no.':'The Zahn melody.','Nordic name (as printed)':'The name a Nordic tune book or hymnal gives this Zahn melody.',
 'Source':'The tune book or hymnal, with page or number.','Status of the Zahn link':'confirmed (opening notes compared, or a source that names the German melody) / probable, with how it was found.',
 'Link stated by':'The source that ties the Nordic name to the Zahn melody.','Tradition':'DK, NO, SV, FI.','Note':'Note on the link.'}.items(): FILEM[('nordic_names_for_zahn_tunes.csv',c)]=m
for c,m in {'Zahn source no.':'Zahn\'s running number of the source in vol. 6 (1893); Anhang and manuscript numbers are prefixed (AI-, AII-, H-).',
 'Year':'Year of the source as Zahn prints it (a year in brackets in Zahn is conjectured: see Notes).',
 'Short form':'How Zahn cites the source in vols. 1–5.','Full title':'Title as Zahn prints it.','Compiler / editor':'Compiler or editor.',
 'Place':'Place of printing (modern German spelling).','Printer / publisher':'Printer or publisher.','Edition / part':'Edition or part.',
 'Type':'hymnal with texts / chorale book / manuscript / liturgy or church order / single print / other.',
 'Library / copy location':'Where Zahn saw the copy (his remark).','Notes':'Short English summary of Zahn\'s remarks (contents, melodies first printed there, editions).',
 'Page':'Printed page of vol. 6 where the entry begins.','Confidence':'How sure the reading of the entry is (high / medium / low).',
 'Derived short form (vol 6 run)':'A short citation form in Zahn\'s manner, made for this list.',
 'Citation variants (vols 1-5)':'The forms in which vols. 1–5 cite this source, with counts.',
 'Rows citing (first source)':'How many Zahn melodies give this as their first source.',
 'Scan page in Zahn vol. 6':'The page of vol. 6 on archive.org (Bayerische Staatsbibliothek scan).'}.items(): FILEM[('zahn_sources.csv',c)]=m
for c,m in {'Zahn source no.':'The source, by its number in zahn_sources.csv.','Digitized copy (link)':'Link to a digitized copy of the book itself (library viewer, catalogue item or IMSLP page).',
 'Host':'Who hosts the copy, and who scanned it where known.',
 'Match with Zahn\'s entry':'same edition: year, place and edition agree with Zahn; probable: taken from a catalogue record, not yet opened; another edition: a different year or edition of the same book; check: edition not stated. A part-only copy says which part.',
 'What the scan is':'Title, place, printer, year and edition of the scanned copy, in brief.','Found':'Date the link was found.'}.items(): FILEM[('zahn_source_scans.csv',c)]=m
for c,m in {'Zahn no.':'The tune, by its Zahn number.','Zahn source no.':'Its first source, by number in zahn_sources.csv.','Cited by Zahn':'Zahn\'s citation of the source, with leaf or page.',
 'Scan of the page (link)':'Link to the scan of that very leaf or page in a digitized copy of the same edition.','Leaf / page':'The leaf (r = recto, v = verso) or page linked.',
 'How the page was found':'How the scan was worked out from Zahn\'s citation, and what was checked; check = not yet confirmed.'}.items(): FILEM[('zahn_tune_source_pages.csv',c)]=m
for c,m in {'Zahn no.':'The tune, by its Zahn number.','Notes (whole melody)':'All notes of the melody as printed in Zahn; the opening is the checked one of zahn_tunes.csv.',
 'Note lengths (whole melody)':'Note lengths, rests and bar lines in the order of the notes, with the signs of "Opening: note lengths"; :| and |: are repeat signs. Slurs, fermatas and small ornaments are left out.',
 'How the melody was read':'By program from the scanned page. Only tunes are listed where the program had no doubt, the opening and the final note agree with the checked ones and there are enough notes for the syllables; single notes may still be wrong.'}.items(): FILEM[('zahn_whole_melodies.csv',c)]=m
for c,m in {'Zahn no.':'The Zahn melody.','Tune name (Cyber Hymnal)':'Name of the tune in the Cyber Hymnal (hymntime.com).','Credit (Cyber Hymnal)':'Composer or source as the MIDI file names it; not checked against Zahn.',
 'MIDI file (Cyber Hymnal)':'Name of the MIDI file; the link goes to the file on hymntime.com.','MIDI file on this site':'Copy of the file in the folder midi/ of the website; only files that the Cyber Hymnal marks as public domain.',
 'Match':"same opening = the notes agree with Zahn's opening; small differences = one or two steps differ; other form = the same tune in another form.",
 'Steps that differ':"How many steps from note to note differ within Zahn's opening.",'Basis of the match':'What agrees besides the notes (title, composer, source, year, meter), or "notes only".'}.items(): FILEM[('cyber_hymnal_tunes.csv',c)]=m
FILEM[('zahn_tunes.csv','Same melody as (whole melodies compared, 2026-12-31)')]='Other Zahn numbers with the same melody, found by comparing all whole melodies in our data with each other (key, note lengths and repeated notes do not count). No remark = the same notes; small differences = some notes differ; probable = part of the melody differs more; other mode = the same steps in major and minor, or in another mode; longer / shorter form = one melody holds the other. another form, says Zahn = Zahn himself calls one a reworking, simplification or other form of the other. The pairs Zahn himself names as the same are in "Same melody as (Zahn)". Pairs that were looked at and not counted as the same are not given here.'
FILEM[('zahn_tunes.csv','Composer from the same melody under another number (2026-12-31)')]='Composer whom Zahn names without doubt for the same melody under another number (given in brackets), where this number has none or a doubtful one. Our conclusion, not Zahn\'s statement; probable = the two melodies are only probably the same.'
FILEM[('zahn_tunes.csv','Older source under another number (2026-12-31)')]='Another Zahn number with the same melody and an older first source, with that source. "older than the book of the composer named here" = the melody was in print or manuscript before the book of the composer named under this number, so that name needs a check. [year] = year of the source where the citation has another or none.'
unk=[]
for title,folder in GROUPS:
    out+=[f'## {title}','']
    for m in [x for x in M if x['file'].startswith(f'data/{folder}/')]:
        fn=m['file'].split('/')[-1]; df=pd.read_csv(f"{REL}/{m['file']}",dtype=str,keep_default_na=False)
        out+=[f"### {fn} ({m['rows']:,} rows)",'',f"From: {m['source_file']}, sheet '{m['sheet']}'.",'','| Column | Filled | Example | Meaning |','|---|---|---|---|']
        for c in df.columns:
            col=df[c]; filled=(col.str.strip()!='').sum(); ex=next((v for v in col if v.strip()),'')
            ex=re.sub(r'\s+',' ',ex)[:60].replace('|','/')
            mean=FILEM.get((fn,c)) or byfile.get((fn,c)) or NEWM.get(c) or bycol.get(c)
            if fn.startswith('other_language') and c in ('Text ID','Text ID(s)'): mean='Project text ID: FI- Finnish, IS- Icelandic, FO- Faroese, CS- Czech (Tranoscius tradition), SK- Slovak, PL- Polish, LT- Lithuanian, KL- Greenlandic, ES- Spanish + number.'
            if fn=='other_language_texts.csv' and c=='Translated from': mean='ID of the text this translates: the German original (DE-), or for Slovak texts the Czech text (CS-) they revise.'
            if not mean:
                mm=re.match(r'(.+) URL$',c)
                if mm: mean=f"Link carried by '{mm.group(1)}' (as a URL)."
                elif re.match(r'QC',c): mean='Note from that quality-control round (what was checked or changed).'
                elif c.startswith('Tune composer (corrected / filled, master v16)'): mean='Tune composer from Zahn master v16 (corrected, or filled from Zahn\'s composer list; "(?)" = hedged).'
                elif c.startswith('Tune source year (corrected, master v16)'): mean='Tune source year from Zahn master v16 (corrected).'
                else: mean='—'; unk.append((fn,c))
            out.append(f'| {c} | {filled:,} | {ex} | {mean} |')
        out.append('')
open(f'{REL}/DATA_DICTIONARY.md','w',encoding='utf-8').write('\n'.join(out)+'\n')
print('columns without a meaning:',len(unk)); [print(' ',u) for u in unk[:60]]
