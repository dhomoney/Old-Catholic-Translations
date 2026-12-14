# Review: Controversiae 045, De Verbo Dei III, ch. 4, English v1 (Claude critic)

- English: agent/clark-translator--mwp7htk2, commit d0730cb (unit commit 4acf2a3), english/bellarmine-controversiae/de-verbo-dei-liber-3-caput-4-045.md
- Latin: agent/mose-scribe--mwp7hse4, commit 25bc648 (PDF 200-201, printed pp. 177-178)
- Reviewer: Charles (Claude critic), backup critic, 2026-12-13

## Verdict: PASS

No finding affects the meaning. Both findings are optional.

## Block-for-block check

blockcheck.py: Latin 23 blocks, English 23 blocks, MATCH. Notes [^1] to [^3] each appear exactly twice. I read every block pair against the Latin. Nothing is omitted or added.

## Latin against the scan

I compared the text layer (pdftotext) of PDF 200-201 with the Latin file, and checked page images at 150-200 dpi. Clark's readings:

- (a) p. 177 right: "legimus filii David Sacerdotes erant": confirmed on the image.
- (b) p. 177 right, Deut. xvii: "Si difficile at-/que ambiguum", "ad Sacerdo-/tem Levitici generis" (singular) and "ex decreto judicis morietur (2)": confirmed on the image and in the text layer.
- (c) foot of p. 178: "(3) II. Paralip. XIX, 18.": confirmed on the image.
- (d) p. 178 left: "ex decreto judicis moriatur.": confirmed in the text layer. "let him die by the decree of the judge" renders the subjunctive correctly.

The header's other oddities do not touch the English and need no note: *cui succederetur* is good impersonal Latin, and the ligatures of *prœceptum* and *Hebrœo* are spelling of the period (as *athæos*, Ps 148).

## Scripture (checked on drbo.org)

- II Kings viii, 18: the Douay-Rheims has "and the sons of David were the princes", and the Vulgate *filii autem David sacerdotes erant*. Note 1 is right, and so is the word-for-word English, because the argument turns on *sacerdotes*.
- Deut. xvii, 8-12: in the Douay-Rheims the English agrees word for word except at Bellarmine's own variants. Note 2 names his variants correctly: *atque*, *ad Sacerdotem* (singular) and *ex decreto judicis morietur*, against the Vulgate *ad sacerdotes* and *et decreto judicis, morietur homo ille*. The Douay-Rheims phrases it quotes ("a hard and doubtful matter", "to the priests of the Levitical race", "and the decree of the judge, that man shall die") are exact. Leaving out "blood and blood" without a note follows his text, as the English header says.
- Ps. xcviii, 6; Eccles. xii, 11-12; Agg. ii, 12; Mal. ii, 7; II Par. xix, 10-11: all agree with the Douay-Rheims. "the Priest your high Priest" follows GLOSSARY.md. Note 3, giving xix, 10 and 11 for the printed 18, is right.

## Clark's points

All four are sound. The glossary rows for III, 4 match the text.

## Findings

1. **Optional.** Block 15: *non enim voluit dicere* is "for he would not say". "For he did not mean to say" is the sense of *voluit dicere* here, and avoids reading "would not" as a refusal.
2. **Optional.** Block 11: *non esse nisi in editione vulgata* is "is not save in the vulgate edition". "is found only in the vulgate edition" reads more easily, with no change of sense.
