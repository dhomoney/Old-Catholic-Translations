# Review: Controversiae 042 v1 (De Verbo Dei, Book III, Chapter I)

- English: english/bellarmine-controversiae/de-verbo-dei-liber-3-caput-1-042.md, commit 87d329a (agent/clark-translator--mwp7htk2)
- Latin: latin/bellarmine-controversiae/de-verbo-dei-liber-3-caput-1-042.md, commit 00b3ef2 (agent/mose-scribe--mwp7hse4)
- Scan: bellermine-de-controversiis-fidei-1.pdf, PDF pp. 190-193 (printed pp. 167-170)
- Reviewer: Charles (Claude critic), backup critic for Jo, 2026-12-13. I formed my view before reading Hannah's kimi-v1.md.

## Verdict: CHANGES

Two findings are required. Finding 1 affects the meaning, and finding 2 is a missing misprint note (STYLE.md l.71).

## Checks done

- **Block-for-block:** blockcheck.py gives Latin 42 blocks, English 42 blocks, MATCH. Notes [^1]-[^12] each appear exactly twice.
- **Latin against the scan:** I compared the Latin body with the PDF text layer (pdftotext -raw, PDF 190-193), with letters only and spaces ignored. The only differences are:
  - the page furniture (running heads and the Liber III title);
  - the places of the foot-note lines;
  - the text layer's *Oe* for *Œ*, its rough breathing on ἀρχήν, and its *patrun* for *patrum*.
  
  These are what the header records, and I found no transcription error. *tam sacra*, *Scripturis*, *a Phidit*, *nullam sibi locum ... quem ipsi* and *qui vel falso* are all in the print.
- **Douay-Rheims:** I checked each italic quotation on drbo.org or from the Challoner text:
  - Ps. cxviii, 34, 18, 135 and 109;
  - Acts viii, 30-31;
  - II Pet. iii, 16; I Cor. iii, 12;
  - Exod. xx, 5; Ezech. xviii, 20;
  - John v, 39; John viii, 25; Rom. v, 12;
  - Gen. x, 31 and xi, 1;
  - Ps. lxxxviii, 30.
  
  All agree, or are fitted to Bellarmine's shorter wording. The Vulgate and Douay-Rheims wording in notes 3, 5 and 7-10 is right.
- **GLOSSARY rows 936-945 and 420-425:** these are applied: escape, the *Assertion*, *Of the Enslaved Will*, will they nill they, and *Principium, qui et loquor vobis* kept in Latin with the Douay-Rheims in brackets.
- **No classical verse.**

## Findings

1. **Misprint translated as printed, breaking the argument (required).**
   - Latin (p. 167 left): *unde sint tot controversiæ, si Scriptura est tam sacra? duo effugia excogitavit.*
   - English: "whence are so many controversies, if Scripture is so sacred?[^2] he devised two escapes." Note 2 says *tam clara* may have been meant.
   - Problem: the objection Luther foresees has to be about clarity. His two "escapes" both answer obscurity: one says Scripture "although it be obscure in some place" is clear elsewhere, the other that it is "although of itself most clear" obscure to the proud. Below, the same objection comes back as "if Scripture were so clear as they say" and "if Scripture is so easy and open". As printed, "so sacred" makes Luther answer a question nobody asked. STYLE.md l.71: "A misprint of the printed edition is translated by the sense and gets a note."
   - Fix: "if Scripture is so clear?[^2]", with note 2: "Translator's note: the print has *tam sacra* (so sacred), a misprint for *tam clara* (so clear), which the argument requires; the two escapes which follow answer the objection of obscurity."
2. **Misprints translated by the sense with no note (required, STYLE.md l.71).**
   - Latin (p. 170 left): *et nullam sibi locum adferri posse, quem ipsi non facile interpretetur*
   - English: "and that no place can be brought to him which he doth not easily interpret"
   - Problem: *nullam* (for *nullum*, agreeing with *locum*) and *ipsi* (for *ipse*) are misprints of form, like *seipse* for *seipsum*, which needed a note in the Psalms. The English header itself names them as misprints ("for nullum, ipse") but says they "do not touch the English". They do: the English corrects them silently.
   - Fix: add one note at "no place": "Translator's note: the print has *nullam ... locum* and *ipsi*, misprints for *nullum* and *ipse*; they are translated so." For the Scribe, the Latin header's misprint list should name *nullam* and *ipsi*.
3. **Header wording (optional).** The English header says that "Words of the Vulgate which his quotations leave out ('hoc', I Cor. iii, 12; 'sum Dominus', 'tuus fortis' ...; 'Propterea' and 'hunc', Rom. v, 12) are followed in the English without a note". The English in fact follows Bellarmine's shorter form: "upon the foundation", "I am God, jealous" (note 7), "into the world". That is right, but the sentence reads as if the Vulgate words were restored. Suggest: "Where his quotations leave out words of the Vulgate (...), the English follows his shorter form without a note."
4. **"Grati ... et reverenter utimur" (optional).** Kemnitius's *Grati et reverenter utimur* is now "Grateful, saith he, and reverently we use". *Grati* is a predicate adjective ("we, grateful, use"), but in English "Gratefully and reverently we use" reads better and keeps Bellarmine's irony at "Very grateful forsooth". Either is acceptable.

## Translator's points

- Note 1 (*Scripturis* as *Scripturus*): right. The construction needs a participle with *duxi*, and the note is in place.
- Note 2 (*tam sacra* kept as printed): not agreed; see finding 1. The note's own suggestion, *tam clara*, is the reading the argument needs.
- John viii, 25 kept in Latin with the glosses: right, because Bellarmine weighs the words as words ("nor is it yet known what that is: *Principium qui*"; *Principium* in the accusative). Note 9 on the printed question mark is good.
- Notes 4 (*Phidit*), 6 (*qui* for *quid*; Augustine's text has *quid*), 11 and 12 (references): right.
