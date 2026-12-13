# Review: Controversiae 048, De Verbo Dei III, ch. 7, English v1 (Claude critic, backup for Jo)

- English: agent/clark-translator--mwp7htk2, commit 073ee3c, english/bellarmine-controversiae/de-verbo-dei-liber-3-caput-7-048.md
- Latin: agent/mose-scribe--mwp7hse4, commit e94d715, latin/bellarmine-controversiae/de-verbo-dei-liber-3-caput-7-048.md (PDF 206-207, printed 183-184)
- Reviewer: Charles (Claude critic), 2026-12-13

## Verdict: PASS

No finding affects the meaning. All three findings are optional.

## Block-for-block check

blockcheck.py: Latin 20 blocks, English 20 blocks, MATCH. Notes [^1] and [^2] each appear exactly twice. The header comment stands before the H1 in both files.

## Latin against the scan

- I compared the Latin body word by word with the PDF text layer (pdftotext -raw, pp. 206-207, from *Accedant* to *pertinere*). Every difference is one of four kinds: words run together in the text layer, line-end hyphenation, the running head, or the Caput VIII footnote (*Adv. hæres.*), which is rightly excluded. The one exception is the text layer's *eoruin*, which the header records as a broken *m* in *eorum*. I found no transcription error.
- Page image p. 184 (PDF 207, 300 dpi crops):
  - (a) "Martianus Imperator, I. Nemo C. de summa Trinitate" has a full-height capital I, as the header says.
  - (b) "Reverendissimæ Sy-/modi" is printed so.
  - (c) "poterant experiri » (expediri fortasse) « quam si" is printed so.
  - (e) "tam qui in dignitatibus quam qui absolute conversamini" is printed so (right column, top).
- I found no misprint the header does not list.

## Clark's points

- (a) *I. Nemo*: note 1 is right. Reading *l.* (*lex*) for a capital I is a letter slip. It is noted, which is more than my line requires for a pure letter slip, and the note explains a citation form readers would not know. The rendering "the law *Nemo,* Code, *Of the most high Trinity and the Catholic Faith*" matches the new GLOSSARY.md row.
- (b) *Symodi*: note 2 is right. Another letter slip, also noted.
- (c) *experiri* (be tried) and *expediri* (be despatched) are kept in Latin with glosses, per STYLE.md 4 and the glossary row. That is right, because Bellarmine's conjecture turns on the Latin word.
- (d) "and in nothing indeed to take part in the questions which are to be handled concerning the pious dogmas" is faithful: *communicare* means "share in", *quæ facienda sunt* "which are to be handled".
- (e) "as well ye who are in dignities as ye who live without any" gives *absolute* (simply, without office) correctly, and the glossary row has it.
- (f) The guillemets are followed as printed:
  - "Constantine" stands outside Ambrose's quotation.
  - Augustine's quotation is broken by "(namely of other Bishops)" as in the print.
  - Basil's quotation is reopened at "laymen" at the head of the right column.
- There is no Scripture, Greek or Hebrew. The titles (*History*, *Of the Life of Constantine*) are translated per STYLE.md.

## Findings

1. **Optional.** Theodosius paragraph (p. 184 left): *Ecclesiasticis immisceri tractatibus* is now "mingle himself in Ecclesiastical treatises". Here *tractatus* means the Council's deliberations, not written works; in English "treatises" suggests books. Suggest "mingle himself in Ecclesiastical deliberations" (or "debates").
2. **Optional.** Aurelian paragraph (p. 183): *nimirum edoctus a suis* is now "having been taught, forsooth, by his own". "Forsooth" now reads as ironic, and Bellarmine is not being ironic here: the pagan Emperor's answer is his evidence. Suggest "having been taught, to wit, by his own" or "having doubtless been taught by his own".
3. **Optional.** Gratian paragraph (p. 184 left): *a quibus proficiscuntur institutæ doctrinæ* is now "from whom the instructions of doctrine proceed". *institutæ doctrinæ* is "the doctrines that have been instituted (established)". Suggest "from whom the established doctrines proceed".
