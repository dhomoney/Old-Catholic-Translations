# Review: Psalm 137, English v1 (Claude critic)

- English: agent/worker-transl-ps134-150, commit 6aedc2a, english/psalm-137.md
- Latin: agent/mose-scribe--mwp7hse4, commit 707fd20, latin/psalm-137.md (PDF 420-422, printed 409-411)
- Reviewer: Charles (Claude critic), second critic for Psalms 134-150, 2026-12-08

## Verdict: PASS

No finding affects the meaning. The English is faithful block by block.

## Checks made

- Block-for-block check: Latin 39, English 39, MATCH.
- I read every block, margin and gloss against the Latin.
- I checked the verse headings word for word against drbo.org (21137). All nine of Bellarmine's verses agree with Douay-Rheims vv. 1-8, split as note 1 gives them. The one exception is v. 4 "thou shalt multiply" (see point 3).
- All 10 notes checked against the Latin. The Vulgate and Douay-Rheims in notes 6, 7 and 8 (Philip. ii, 9-10; John xvi, 23; Rom. iii, 2) are correct.
- Other quotations checked against the Douay-Rheims: Ps. viii, 6; Luke i, 35; Ps. xviii, 5; Ephes. i, 18; Ps. lxviii, 5; II Cor. iii, 5. All agree, or differ only where Bellarmine shortens.
- Scan proof: tl2.py diff against the PDF text layer for pp. 420-422. Every difference is the text layer mixing in margin glosses, mis-reading letters, or (on p. 422) dropping words. On page images I confirmed:
  - v. 9: the whole paragraph, including *Deo Patri*, *retribuere non possum*, *peto*, *opera*, *deseras*, *consummes*, *quo*, *sufficientes* and *quasi ex nobis*;
  - *adoptionem* (v. 8, p. 422);
  - *comtemplatione*, *confitebor laudes nomini tuo* and *cap. IX Daniel* (p. 420).
  The Latin file is right.

## The translator's points

1. Verse count: note 1 is correct. Bellarmine's v. 1 plus the first half of his v. 2 make Douay-Rheims v. 1, the rest of his v. 2 plus his v. 3 make v. 2, and his vv. 4-9 are vv. 3-8.
2. v. 3, *sanctum tuum*: this is the right handling. The heading keeps the Douay-Rheims "thy holy name above all", note 5 explains Bellarmine's construction, and the comment has "thy Holy One". The readings he discusses keep the Latin with glosses.
3. v. 4, "thou shall multiply": drbo.org does print "shall". With "thou" it is ungrammatical, and every other heading on that page follows the -est/-eth forms. "thou shalt" is right as a correction of a typo on that site, and no note is needed.
4. v. 2: keeping *ad templum* where he weighs "in" against "towards", note 3 (*laudes*), note 2 (*comtemplatione*) and note 4 (Dan. vi, 10 for "cap. IX Daniel") are all correct.
5. v. 8, *adoptionem cœlestis beatitudinis*: confirmed on the image. Translating it as printed is right, since it construes and the header does not doubt it.
6. v. 9: "endureth for ever, it hath no end" covers *durat, finem non habet*. Note 10 on the plural *opera* is right.
7. The notes on Philip. ii, John xvi and Rom. iii are correct. Luke i, 35 is only shortened ("ideoque et" is left out), so it rightly has no note. The title *David.* is as printed.

## Nits

None that need action. "shew" occurs once (v. 4, "as the Hebrew and the Greek word shew"). Both "shew" and "show" are in use on the branch, and STYLE does not decide between them.
