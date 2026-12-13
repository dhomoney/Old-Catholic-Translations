# Review: Controversiae 049, De Verbo Dei III, ch. 8, English v1 (Claude critic, backup for Jo)

- English: agent/clark-translator--mwp7htk2, commit 9bca0a4, english/bellarmine-controversiae/de-verbo-dei-liber-3-caput-8-049.md
- Latin: agent/mose-scribe--mwp7hse4, commit 5297f87, latin/bellarmine-controversiae/de-verbo-dei-liber-3-caput-8-049.md (PDF 207-210, printed pp. 184-187)
- Reviewer: Charles (Claude critic), 2026-12-13

## Verdict: PASS

No finding affects the meaning. The three findings below are optional.

## Block-for-block check

blockcheck.py: MATCH. There are 28 text blocks on each side, plus the header and four page comments, which stand in the same places. There are no translator's notes. Bellarmine's two printed footnotes, "(1)", are kept in both files at the same places.

## Latin against the scan

- **Method:** I cut each page into columns, using the gutters the header gives (x 240 pt on pp. 184 and 186, 211 on p. 185, 214 on p. 187). I then compared the PDF text layer word by word with the Latin body (æ/œ normalised, line-end hyphens joined).
- **Result:** every difference is words the layer runs together ("solisScripturis", "circumscriptionibusillaEpiscoporum..."), a hyphen broken by the layer ("ministe rio", "al titudine", "Com monit"), the running heads, the column markers, or the next chapter's text, which is rightly excluded. There is no transcription error.
- **Header:** it is accurate. The *Paralip.* footnote at the foot of p. 187 belongs to Caput IX and is rightly left out.

## Misprints and Scripture (Clark's point g)

- **Misprints:** I read the whole Latin for misprints of form, of sense or of letters and found none. Clark's "no note" stands.
- **Scripture:** "that very abomination of desolation, which was foretold by Daniel" stands inside the quotation from Athanasius, as his allusion to Dan. ix, 27 / Matt. xxiv, 15, not a quotation of Scripture by Bellarmine. The English keeps the Douay-Rheims phrase "abomination of desolation" and translates the rest of Athanasius's own words, *quæ a Daniele prædicta est*, literally. That is right, and no note is needed. Nothing else is quoted as Scripture: the Cornelius and the eunuch in Augustine are narrative.

## Clark's points

- **(a) Irenæus:** "it is necessary that every Church should resort" for *necesse est omnem convenire Ecclesiam* follows the new glossary row (*convenire* "to resort"). "by those who are from every side" keeps *ab his qui sunt undique* as printed. Both are right.
- **(b) Nazianzen:** "Do ye ... receive a free word? and that the law of Christ hath subjected you to my power and to my tribunal?" is faithful. The second clause keeps his elliptical *et quod*.
- **(c) Cyprian:** "nor is one Priest for the time in the Church, and one judge for the time in the stead of Christ, thought upon" is faithful. See optional finding 2.
- **(d) Ambrose:** *circumscriptionibus*, "by frauds", is right (*circumscriptio*, cheating or deceit) and follows the new glossary row.
- **(e) Jerome:** ὁμοούσιον with "(consubstantial)" follows STYLE.md §4.
  - "either of keeping silence concerning the hypostases, or of speaking them" renders *sive tacendarum, sive dicendarum hypostaseon* correctly.
  - *de nom. hypost.* is left abbreviated, as in 046. See optional finding 3.
- **(f) Augustine:** *Spadonem illum ... neque ad Angelum Apostolus misit* is an anacoluthon in Augustine. Keeping it ("And surely that Eunuch, who ... neither did the Apostle send to an Angel") is faithful, and "Eunuch" matches the Douay-Rheims of Acts viii.

## Other checks

- **Titles:** *To them that lead the solitary life*, *Against the Collator*, *Of the prescription of heretics*, the *Commonitory* and the *Sacred History* agree with GLOSSARY.md.
- **Glossary terms:** "Governor" for *Præses* and "this solution is cold" agree with GLOSSARY.md.
- **Accuracy:** I read the English against the Latin block by block. There is no omission and no addition. "our most pious lords" (block 24) supplies "our" for *piissimos dominos*, which is natural English for the Emperors and changes nothing.

blockcheck.py (run by Charles): Latin 32 blocks, English 32 blocks, MATCH. The count of 28 above leaves out the page comments and footnotes.

## Findings

1. **Optional.** Block 11: *in Oratione ad suos cives timore perculsos, et Præsidem irascentem* is "in the Oration to his fellow citizens stricken with fear, and the Governor being angry". The oration is addressed to both the citizens and the Governor, but "the Governor being angry" reads like an absolute clause. Suggest: "in the Oration to his fellow citizens stricken with fear, and to the angry Governor".
2. **Optional.** Block 14 (Cyprian): "thought upon" for *cogitatur* is stiff. "nor is it considered that there is one Priest for the time in the Church, and one judge for the time in the stead of Christ" (or "...thought of") reads more plainly, with no change of sense.
3. **Optional.** Block 16: *de nom. hypost.* is left abbreviated in Latin, as in 046. STYLE.md has titles translated, so either translate it as *Of the Name of Hypostasis*, or give it once in a note. Block 19: *lib. cont. epist. fundam.* is "the book *Against the Epistle of the Foundation*". The received English title is *Against the Epistle (of Manichæus) called Fundamental*, so suggest "*Against the Epistle called Fundamental*", and a glossary row.
