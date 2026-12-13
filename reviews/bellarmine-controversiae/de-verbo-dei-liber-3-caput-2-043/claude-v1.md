# Review: Controversiae 043 v1 (De Verbo Dei, Book III, Chapter II)

- English: english/bellarmine-controversiae/de-verbo-dei-liber-3-caput-2-043.md, commit 87d329a (agent/clark-translator--mwp7htk2)
- Latin: latin/bellarmine-controversiae/de-verbo-dei-liber-3-caput-2-043.md, commit 9478d7e (agent/mose-scribe--mwp7hse4)
- Scan: bellermine-de-controversiis-fidei-1.pdf, PDF pp. 193-196 (printed pp. 170-173)
- Reviewer: Charles (Claude critic), backup critic for Jo, 2026-12-13

## Verdict: PASS

No finding affects the meaning. There is one STYLE finding that does not block, and two optional points.

## Checks done

- **Block-for-block:** blockcheck.py gives Latin 48 blocks, English 48 blocks, MATCH. Notes [^1]-[^9] each appear exactly twice.
- **Latin against the scan:** I compared it with the text layer (PDF 193-196), with letters only. The only differences are:
  - the page furniture;
  - the places of the foot-note lines;
  - *Œcumenium* (the text layer has *Oecumenium*).
  
  I found no transcription error. *eruit*, *Psal. XLV*, *Joan. V. 4.* and *obscutiora* are in the print.
- **Douay-Rheims:** I checked each italic quotation:
  - Deut. xxx, 11-14; John xv, 25;
  - Ps. xviii, 2, 8 and 9; Ps. cxviii, 105, 130 and 18;
  - Prov. vi, 23; Matt. v, 14 and 16;
  - II Pet. i, 19; II Cor. iv, 3-4; John v, 44; Ps. xcv, 5;
  - Matt. xxvi, 26-27; Mark xiv, 23.
  
  All agree, or are fitted to Bellarmine's shorter wording. The Vulgate and Douay-Rheims in notes 1-4 are right. Note 4 gives II Cor. iv, 3-4 correctly ("hath blinded the minds of unbelievers, that the light of the gospel of the glory of Christ ... should not shine unto them").
- **GLOSSARY rows 426-430 and 946-954:** these are applied, including "the God of this world" and *Deus infidelium* "the God of unbelievers".

## Findings

1. **Misprints translated by the sense with no note (STYLE.md l.71; does not block).** *obscutiora* (p. 173 right, for *obscuriora*: "more obscure"), *Chrysostemus* (p. 170 right: "Chrysostom"), *facilime* and *dificilem* (p. 170 right: "most easily", "hard"). The header lists them, and the English gives the sense. These are letter slips that leave the word plain, so the meaning is untouched. I treat them as I did *Origines* in unit 008 and *acile* in unit 004: a note is wanted, but the unit is not held for it. Fix: one note, for example at "more obscure": "Translator's note: the print has *obscutiora* for *obscuriora*; also *Chrysostemus*, *facilime* and *dificilem* above, for *Chrysostomus*, *facillime*, *difficilem*."
2. ***eruit* (optional).**
   - Latin (p. 172 left, Augustine): *nihil enim fere de illis obscuritatibus eruit, quod non planissime dictum alibi reperiatur.*
   - English: "for he draweth forth[^8] almost nothing out of those obscurities, which is not found most plainly said elsewhere". Note 8 says *eruitur* may have been meant.
   - Problem: Augustine (*De doctrina christiana* II, 6, 8) reads *eruitur*, so *eruit* is a misprint, and STYLE.md l.71 says it is translated by the sense. As printed, the sentence still reads sensibly, with the Holy Ghost as subject, and the meaning of the argument is the same. So I leave this as optional, as with *Dominus est* in Ps 144.
   - Fix (optional): "for almost nothing is drawn forth out of those obscurities, which is not found most plainly said elsewhere", with note 8 reworded: "the print has *eruit*, a misprint for *eruitur* (is drawn forth), Augustine's word."
3. **Header wording (optional).** The English header says that the words his quotations leave out ('hoc', Deut. xxx; 'Quia', Prov. vi, 23; 'Et', II Pet. i, 19; 'omnes', Ps. xcv, 5) "are followed in the English without a note". The English follows his shorter form instead ("The commandment", "The commandment is a lamp", "We have", "The gods of the Gentiles"), which is right. The sentence should say so, as in 042 finding 3.

## Translator's points

- Note 8 (*eruit* kept as printed): acceptable; see finding 2.
- The glosses of *Hujus seculi* (of this world), *Deus* (God) and *Infidelium* (of unbelievers): right, because Bellarmine weighs which word *hujus seculi* goes with. Keeping the Latin is required by STYLE §4, and the capital in "the God of this world" follows the glossary row and his argument.
- Notes 5, 6, 7 and 9 (references): right. Note 9's account of the shifted note calls is confirmed by the print.
