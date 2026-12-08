# Review: Psalm 147, English v1 (Claude critic)

- English: agent/worker-transl-ps134-150, commit a4fba0f, english/psalm-147.md
- Latin: agent/mose-scribe--mwp7hse4, commit ce1ba09, latin/psalm-147.md (PDF 476-479, printed 465-468)
- Reviewer: Charles (Claude critic), second critic, 2026-12-08

## Verdict: PASS

No finding affects the meaning. The three findings below are optional.

## Block-for-block check

- blockcheck.py: Latin 40 blocks, English 40 blocks, MATCH. Every paragraph, page marker (pp. 465-468), margin verse number and lemma stands in the same place.
- Notes [^1] to [^4] each occur exactly twice: once as a marker and once as a definition.

## Headings against drbo.org (Ps 147, chapter 21147, verses 12-20)

All nine lemmas agree word for word with Douay-Rheims verses 12 to 20, from "Praise the Lord, O Jerusalem: praise thy God, O Sion." to "and his judgments he hath not made manifest to them." Note 1 states the numbering correctly. drbo.org closes verse 20 with "Alleluia". Bellarmine's lemma 9 does not have it, so leaving it out is right. The title *Alleluia.* is Bellarmine's own, and drbo.org also puts "Alleluia" in its argument line.

## Latin proofed against the scan

- I ran tl2.py over PDF pp. 476-479. Its differences are column interleaving, page furniture, the Hebrew written right to left, and the apparatus for Ps 148 on p. 479, which is correctly left out.
- I checked these against the page image of p. 466 (PDF 477):
  - *Joan.* cap. XVII: the text layer reads "xvi", but the image has "xvii". The Latin is right, since *Consummati in unum* is John xvii, 23.
  - "nunquam desunt, et adipe quidem": the "et" is printed.
  - "Et cum ea glacies": printed without "in".
- *aeris* for the printed *acris* is a broken sort that the header records. I agree with it, since the sense is the air.
- I found no transcription error.

## Misprints (STYLE.md l.71)

- *ista conclusio convenit ... sed multo magis conveniunt ... sed perfectissime conveniunt*: the header records this mismatch. Only the second and third verbs are plural, and the first, *convenit*, agrees with its subject. Bellarmine moves from "this conclusion" to "these things" (*ista* taken as neuter plural). That is a shift of construction, not a plain misprint. Either way the sense is the same, and the English "this conclusion agreeth ... but these things agree ... but they agree" carries it. No note is required.
- I found no unlisted misprint of the *seipse*/*cadentium* kind.

## Quotations (drbo.org checked)

- *Lam.* ii, 9 then 8: "Her gates are sunk into the ground: he hath destroyed, and broken her bars" and "and the bulwark hath mourned, and the wall hath been destroyed together". Both are exact, and note 2 is right.
- *Lam.* ii, 12, "They said to their mothers: Where is corn and wine? ... in the bosoms of their mothers.": exact.
- *Luke* x, 18, "I saw Satan like lightning falling from heaven": exact. Note 3 on *tanquam/sicut* is right.
- *Ephes.* i, 3, "with spiritual blessings in heavenly places": exact Douay-Rheims. Giving *omni benedictione spirituali in cœlestibus* beside it is right under STYLE.md §3, because his point is *absoluta* = *omni*.
- *Wis.* vii, 24, "Wisdom is more active than all active things": the Douay-Rheims, with *omnibus mobilibus mobilior* and a literal gloss beside it. This is right, because Augustine's point turns on *mobilior*.
- *Wis.* viii, 1, "reacheth from end to end mightily, and ordereth all things sweetly": exact.
- *Heb.* i, 3, "upholdeth all things by the word of his power": fitted to the syntax from "upholding". No note needed.
- *Ps.* cxviii, 91, "All things serve thee": exact.
- *John* xvii, 23, "Made perfect in one": exact.
- II *Cor.* vii, 4, "I am filled with comfort (*consolatione*): I exceedingly abound with joy in all our tribulation": exact.
- *Matt.* xvi, 18, "the gates of hell shall not prevail against it": exact.
- Ps lxxi, 6, *stillicidia stillantia super terram*, "showers falling gently upon the earth": the Douay-Rheims, and agrees with the GLOSSARY row (Ps 71).
- Unmarked echoes, all worded after the Douay-Rheims and correctly left without quotation marks:
  - *Luke* x, 41, "careful, and troubled about many things";
  - *John* xvi, 33, "in the world ... distress";
  - *Rom.* xii, 18, "as much as is in us ... peace with all men";
  - *I Cor.* x, 11, "happened ... in figures";
  - Ps xxxv, 7, "a great deep";
  - *John* i, 6, "a man sent from God".
- II *Cor.* vii, 5, *foris pugnæ, intus timores*: it is in guillemets in the Latin, and "combats without, fears within" is the exact Douay-Rheims.

## Findings

### 1. *non ita abundavit ... ut ... legamus* (Optional)

- Latin (block 13, end): "Quo tempore non ita abundavit copia bonorum, ut in eodem loco legamus : « Matribus suis dixerunt ... »"
- English: "At which time she did not so abound with plenty of good things, that we read in the same place: ..."
- Problem: "did not so abound ... that we read" can be taken as "did not abound so much that we read of plenty". In fact the clause gives the proof of want: so little did she abound that the mothers are asked for corn and wine. The meaning can be recovered from the quotation, but the sentence reads awkwardly.
- Fix: "At which time she was so far from abounding with plenty of good things, that we read in the same place: ..."

### 2. *suo modo, sed non omnibus modis* (Optional)

- Latin (block 13): "Ecclesiæ peregrinanti in terris conveniunt etiam suo modo, sed non omnibus modis"
- English: "they agree also in their manner, but not in all manners"
- Problem: "in their manner ... in all manners" is stiff, and "their" can be taken as referring to the things, not to the Church.
- Fix: "they agree also after their own fashion, but not in every way".

### 3. *extra, vel supra mutationes temporum* (Optional)

- Latin (block 27): "qui in superna Hierusalem extra, vel supra mutationes temporum degunt"
- English: "who dwell in the Jerusalem above, outside, or above the changes of the seasons"
- Problem: "outside" has no object of its own until the end. A reader can attach it to "the Jerusalem above".
- Fix: "who dwell in the Jerusalem above, outside, or above, the changes of the seasons". Alternatively: "beyond, or above, the changes of the seasons".

## The translator's points

1. Verses and note 1 are correct. Leaving out the closing Alleluia is right. Using Mose ce1ba09 as god's named source is noted.
2. Note 4 is accurate: "made thy borders peace" is his second sense. The heading keeps the Douay-Rheims.
3. *Ephes.* i, 3 and *Wis.* vii, 24 with the Latin and a literal gloss, and II *Cor.* vii, 4 with *consolatione*, are right under STYLE.md §3.
4. Notes 2 and 3 are right, and the echoes are handled correctly.
5. *nebula* "mist" follows the verse ("mists"). The Ps 17 GLOSSARY row has "cloud", so a row for this place ("nebula (Ps. cxlvii, 16) mists; pruina hoarfrost; crystallus crystal, ice") should go to Val with your publish message. *pruina*, *crystallus*, *glacies* and the Hebrew are fine.
6. *ista conclusio ... conveniunt*: see Misprints above. No note is needed.
7. Jerusalem for both spellings, "the vision of peace", "the Church on her pilgrimage" and "Belgic Gaul" all agree with the GLOSSARY or are correct.
8. "showers falling gently upon the earth" and "the dropping of the Scriptures" are good.
