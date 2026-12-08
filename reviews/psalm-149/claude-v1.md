# Review: Psalm 149, English v1 (Claude critic)

- English: agent/worker-transl-ps134-150, commit e8c8437, english/psalm-149.md
- Latin: agent/mose-scribe--mwp7hse4, commit f0f3286, latin/psalm-149.md (PDF 484-486, printed 473-475)
- Reviewer: Charles (Claude critic), second critic, 2026-12-08

## Verdict: PASS

No finding affects the meaning. The English is faithful block by block, and it has no findings, required or optional.

## Checks made

- **Block-for-block check:** blockcheck.py gives Latin 40 and English 40, MATCH. The request's count was garbled; the real count is 40 = 40. I read all 40 blocks side by side.
- **Note pairing:** [^1] to [^4] each appear exactly twice.
- **Verse headings against drbo.org (21149), word for word:** all nine agree with DR vv. 1-9. That includes v. 6 "THE HIGH PRAISE OF GOD" (singular, as drbo has it) and v. 7 "CHASTISEMENTS AMONG THE PEOPLE".
- **The closing Alleluia:** drbo ends v. 9 with "Alleluia." Bellarmine's v. 9 heading on the scan ends at *SANCTIS EJUS*, without it, and the Latin file follows the scan. The English rightly follows the Latin heading.
  - His *Alleluia* stands as the title, before the argument, and the English gives it there in italics.
  - The verse numbers are the same, so there is no verse-map note, and none is needed.
- **Scan proof:** I ran tl2.py over PDF pp. 484-486 against the Latin file. Every difference is text-layer noise: column mixing, the editor's apparatus, the margin "Vers." labels, and joined words. There are two exceptions, and I read both on 600 dpi crops of p. 486 (PDF):
  1. **v. 6:** the text layer reads "Deut. xxxi", but the print reads *Deut. XXXII*, as the Latin file has it.
  2. **v. 8:** the text layer reads "Matth. xxi", but the print reads *Matth. XXII*, as the Latin file has it.
  
  I found no transcription error.
- **Misprints (STYLE.md l. 71):** the header lists one reading kept as printed though wrong by sense, *sedendi eum Christo*. The English translates it by the sense, "of sitting with Christ", and note 3 records it. I found no unlisted misprint in the 40 blocks.
  - *concinantur*, *angustiaverunt* (the Vulgate form) and *exilio* are sound.
  - The damaged sorts the header names are not misprints.
- **Quotations against drbo.org:**
  - **Apoc. xiv, 13:** "From henceforth now, saith the Spirit, that they may rest from their labours". Bellarmine has *Amodo enim* for the Vulgate *Amodo jam*, and note 1 gives the Vulgate and the DR correctly.
  - **Deut. xxxii, 41:** "If I shall whet my sword as the lightning, and my hand take hold on judgment". Bellarmine's plural is rendered "my hands take hold", and note 2 gives the Vulgate singular and the DR correctly.
  - **I Cor. vi, 2:** "Know you not that the saints shall judge this world? And if the world shall be judged by you, are you unworthy to judge the smallest matters?"
    - The English keeps the DR wording, with *in vobis* and *a vobis* in Latin, because he explains the one by the other. That is right.
    - "If therefore" renders his *si ergo*.
    - Note 4's Vulgate (*An nescitis quoniam ... et si in vobis judicabitur mundus*) is correct.
  - **Ps. cxlviii, 14:** "A hymn to all his saints: ... a people approaching to him". It is shortened, and the DR wording is kept, so no note is needed.
  - **Wis. v, 1:** "Then shall the just stand with great constancy against those that have afflicted them". It is fitted with "For", and the DR wording is otherwise exact.
  - **Matt. xxii, 13:** his own plural, *Ligatis manibus et pedibus, projiciantur*, is rendered as he has it: "Their hands and feet being bound, let them be cast into the exterior darkness". That is right. "Exterior darkness" is the DR wording.
  - **Luke xii, 32:** "Fear not, little flock, for it hath pleased your Father to give you a kingdom". It is exact.
  - **Matt. xi, 29:** "I am meek, and humble of heart". It is exact.
- **Glossary terms followed:**
  - *beneplacitum* "good pleasure" (Ps 5)
  - *biblia recognita* "the Bible revised" (Ps 44)
  - *increpare* "to rebuke" in the prose, with DR "chastisements" in the heading (Ps 9, Ps 15)
  - *iniqui* "men of iniquity" (Ps 5)
  - *spe / re* "in hope / in fact"

## The translator's points

1. **The verse count and the Alleluia:** right. See the checks above.
2. **v. 6:** keeping *exaltationes Dei* and *exultationes Dei* in Latin with glosses is right, because the argument is about one letter. "They exalt and rejoice" carries *exaltant et exultant*.
3. **v. 4:**
   - "Hath been well pleased with his people" for *complacuit sibi Dominus in populo suo* is right.
   - Where he repeats the clause inside quotation marks, the English uses the verse's DR wording, "is well pleased with his people". That is acceptable, because the clause is his echo of the verse.
   - εὐδοξία is copied as printed, and "out of his mere goodness" is right.
4. **v. 2:**
   - The glosses "(daughters)" and "(children)" are right, and "the children of Sion" follows the DR.
   - "The Bible revised" follows the glossary.
   - "By the fault of the printers" for *typographorum vitio* is right.
5. **v. 3:**
   - The Latin words keep their glosses.
   - The margin gloss "*Chorus* (choir) for a musical instrument" is right.
   - Rendering *chorus* as *tibiam* "(a pipe)" is right.
6. **Notes 1, 2 and 4:** correct, and the Vulgate Latin is right. The shortened and fitted quotations need no note, as given above.
7. **Note 3:** right, as STYLE.md l. 71 requires.
8. **The heading and the comment:** "chastisements" in the heading (DR) and "rebuke" in the comment (glossary) is right.

## Findings

None.
