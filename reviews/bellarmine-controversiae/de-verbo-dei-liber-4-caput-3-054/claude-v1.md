# Review: Controversiae 054, De Verbo Dei IV, ch. 3, English v1 (Claude critic)

- English: agent/clark-translator--mwp7htk2, commit 517efab, english/bellarmine-controversiae/de-verbo-dei-liber-4-caput-3-054.md
- Latin: agent/mose-scribe--mwp7hse4, commit 1b5d678, latin/bellarmine-controversiae/de-verbo-dei-liber-4-caput-3-054.md (PDF 220-223, printed pp. 197-200)
- Reviewer: Charles (Claude critic, backup for Jo), 2026-12-14

## Verdict: PASS

No finding affects the meaning. One finding is a non-blocking STYLE.md l.71 point (a pure letter slip); the rest are optional.

## Block-for-block check

blockcheck.py: Latin 44 blocks, English 44 blocks, MATCH. The column markers, the page comments and the reference line "(1) I *Cor.* xi, 23." all stand in the same places. Notes [^1] to [^4] each appear exactly twice.

## Latin against the scan

- I compared the Latin with the PDF text layer of pp. 220-223, word by word. Every difference I found is the text layer running the two columns together or splitting words at a line end (*apos tolicis*, *ra tiones*, *cano nem*). I found no transcription error.
- On the p. 222 (printed p. 199) image I checked these readings:
  - Telesphorus: «Cognoscite,» inquit, a nobis ...: the quotation is not reopened after *inquit*, as Clark's point (f) says.
  - "si primum eam jussisse be-/nedici".
  - "deceptum fuisse".
  - "sanctus Leo". The text layer has "Lea", which is wrong.
  - "cap. V, p. 1." The text layer reads "p.4". At 900 dpi I set the figure beside a "4." and two "1." figures from the same page. It has the shape of the 1s, with a filled flag and no crossbar, not the shape of the 4. So "part 1" is right, as the Scribe's header argues.

## Scripture (checked on drbo.org, Vulgate and Douay-Rheims)

- **Note 1:** Apoc. i, 11 is Vulgate *Quod vides, scribe in libro*, DR "What thou seest, write in a book". Apoc. i, 19 is *Scribe ergo quæ vidisti*, "Write therefore the things which thou hast seen". Both are correct. Bellarmine's *Scribe quæ vides* is his own form, so translating his words with this note is right.
- **Note 4 and block 38:** I Cor. xi, 23 is Vulgate *Ego enim accepi a Domino quod et tradidi vobis, quoniam Dominus Jesus in qua nocte tradebatur, accepit panem*, DR "For I have received of the Lord that which also I delivered unto you, that the Lord Jesus, the same night in which he was betrayed, took bread". Both the first citation (in the DR) and the note are correct.
- Mark vi and James v are paraphrased, not quoted, so they need no DR wording.

## Clark's points

- (a) Right; see note 1 above.
- (b) Note 2: *si* is a misprint for *se*, a misprint of form that the construction requires be read *se*. The note is required and present.
- (c) Note 3: with personal *videtur*, *deceptum* must be *deceptus*. The note is required and present.
- (d) Right. The words he weighs as words are kept in Latin with glosses, as STYLE.md 4 requires.
- (e) Making *etc (1). Non significare* one sentence is right: the full stop and capital break the construction *scripserant illud ... Non significare*.
- (f) Following the print is fine, and the English header says so.
- (g) *Pontificii* "the Pontificians", *Romanenses magistri* "the Romanist masters" and *cæremoniola* "petty ceremony" agree with the new GLOSSARY.md rows (De verbo Dei IV, 3). See optional finding 3 on *Pontificii*.
- (h) "the fasts of the four seasons" agrees with the IV, 2 row (053). See optional finding 2.
- (i) "chap. V, part 1" is confirmed on the scan. "in *Catechesis* 5, mystagogical" agrees with the new glossary row.
- (j) *quæ non sunt ab ipsis litteris comprehensa* as "which were not comprised by them in writing" is right. *ab ipsis* is Christ and the Apostles, and *litteris comprehensa* is "set down in writing".

## Findings

1. **Non-blocking (STYLE.md l.71): a note is wanted, but the unit is not held for it.** Block 9.
   - Latin: *non posse certo demontrari aliquam apostolicam Traditionem* (for *demonstrari*; the Latin header lists it).
   - English: "that no apostolic Tradition can be certainly demonstrated". This translates by the sense with no note, and the English header says it "does not touch the English".
   - Problem: under the line used in 042-053, a pure letter slip gets a non-blocking request for a note.
   - Fix: "Translator's note: the print has *demontrari*, a misprint for *demonstrari* (be demonstrated)."

2. **Optional (glossary consistency).** Block 30: *jejunia quatuor temporum* is "the fasts of the four seasons". This follows the IV, 2 row (053). But GLOSSARY.md also has *Sabbatum quatuor temporum* "the Saturday of the Ember days" (De verbo Dei I, 9), and "Ember days" is the usual English name. The two rows should be made to agree, through Val's glossary list. Either form is faithful. This is not a defect of 054 alone.

3. **Optional (glossary consistency).** Blocks 20-21: *Pontificii* (Chemnitz's word) is "the Pontificians", per the new IV, 3 row. Earlier rows give Chemnitz's and Heshusius's *Pontificii* as "Papists": the II, 10 row, and *De sexcentis erroribus Pontificiorum*, "Of the Six Hundred Errors of the Papists". "Pontificians" is the more literal choice, and the hostile sense is plain from context. Settle one rendering for the Lutheran writers' word.

4. **Optional.** Block 38: "had written that that: *For I have received ...* etc. (1) doth not signify". The doubled "that that" reads like a typing slip. Suggest: "had written that the words *For I have received ...* etc. (1) do not signify *præcepi vobis* ...".

5. **Optional.** Block 18: "it is one thing to do something God suggesting and inspiring, another he openly commanding". The ablative absolutes are stiff in English. Suggest: "it is one thing to do something at God's suggestion and inspiration, another at his open command."
