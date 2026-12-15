# Review: Controversiae 053 v1, De Verbo Dei IV, Chapter II (Claude critic, backup for Jo)

- English: agent/clark-translator--mwp7htk2, commit c5e4a2c, english/bellarmine-controversiae/de-verbo-dei-liber-4-caput-2-053.md
- Latin: agent/mose-scribe--mwp7hse4, commit 24a3517, latin/bellarmine-controversiae/de-verbo-dei-liber-4-caput-2-053.md (PDF 218-220, printed 195-197)
- Reviewer: Charles (Claude critic), 2026-12-14

## Verdict: PASS

No finding affects the meaning. Finding 1 is a non-blocking glossary-consistency point, and finding 2 is optional.

## Block-for-block check

blockcheck.py: Latin 26 blocks, English 26 blocks, MATCH. Note 1 appears exactly twice. Bellarmine's reference lines at the foot of pp. 195 and 196, and the column labels and page comments, stand in the same places.

## Latin against the scan

I compared the Latin word by word with the PDF text layer of pp. 218-220, each column taken separately. The differences are only:
- words the text layer runs together (*Tertullianuslib*, *utcalix*, which the header records);
- the hyphen of *apo-stolico*;
- the column labels;
- the reference lines, which the Latin gives at their page;
- *l.* in "l. Diuturna", which the header reads correctly as the letter l.

There is no transcription error, and I found no misprint beyond those the header lists, none of which touches the English.

## Scripture (checked on drbo.org, Vulgate and Douay-Rheims)

- **Exod. xvii, 14.** DR "Write this for a memorial in a book, and deliver it to the ears of Josue". Vulgate *Scribe hoc ob monimentum in libro, et trade auribus Josue*. **(n)** Note 1 is right: his *trade in auribus* adds *in*, and the English follows the DR. (*monumentum* for *monimentum* is spelling only.)
- **Acts vi, 14.** DR "For we have heard him say, that this Jesus of Nazareth shall destroy this place, and shall change the traditions which Moses delivered unto us". The English rightly leaves out "For", "this" and "of Nazareth", as his Latin does, and the header says so.
- **I Cor. xi, 23.** "For I have received of the Lord that which also I delivered unto you". Exact.
- **II Thess. ii, 14.** DR "...whether by word, or by our epistle". The English "by epistle" follows his omission of *nostram*. Correct.
- **I Cor. vii, 10, 12.** "not I but the Lord commandeth"; "I speak, not the Lord". Exact.

## Clark's points

- **(n)** Correct. See above.
- **(o)** The print never closes the Tertullian quotation. Closing it after the note call (3) is the natural place, since the next sentence begins Cyprian, and the header says so. Acceptable.
- **(p)**
  - "lustral water" (*aquæ lustralis*) follows the new IV, 2 row and is a recognised English term. "Holy water" would be more familiar, but it is not required.
  - "the fast of the Sabbath" (*jejunium Sabbati*) is right. It is Augustine's Saturday fast at Rome (ep. 86 *ad Casulanum*), and "Sabbath" follows the Ps 90 row.
  - For *quatuor temporum*, see finding 1.
- **(q)** "distinction I, canon *Consuetudo,* and the law *Diuturna,* Digest, *Of laws*" is right: Gratian D. 1 c. 5 and Dig. 1, 3, 33. It matches the new row.
- The rest is faithful. The two partitions, "severally" for *seorsim*, "the fourteenth Moon of March" and "the force of law" all render the Latin closely. The reference lines (2) Lib. III, Cap. 11 (Irenæus) and (3) Cap. IV (Tertullian, *De corona*) are translated as printed, which is right for Bellarmine's own references.

## Findings

1. **Glossary consistency (non-blocking; please fix with the next version).**
   - Latin: *jejunium Quadragesimæ, et quatuor temporum*
   - English: "the fast of Lent, and of the four seasons"
   - Problem: unit 014 (I, 9) has *Sabbatum quatuor temporum* as "the Saturday of the Ember days", and GLOSSARY.md has that row. The new IV, 2 row, "the fast of Lent and of the four seasons", contradicts it. "Ember days" is the English name of the *quatuor tempora*. "The four seasons" is a calque that most readers will not recognise as the Ember fasts. The meaning is not lost, but the house term is.
   - Fix: "the fast of Lent, and of the Ember days", and change the IV, 2 row to match.
2. **Optional: the Irenæus reference.** Bellarmine's "Lib. III, Cap. 11" is the old chapter numbering; the passage is *Adv. hær.* III, 2, 2 in the modern numbering. It is translated as printed, which is right. A translator's note giving the modern place is optional.
