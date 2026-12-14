# Review: Controversiae 047, De Verbo Dei III, ch. 6, English v1 (Claude critic)

- English: agent/clark-translator--mwp7htk2, commit d0730cb (unit commit d0730cb), english/bellarmine-controversiae/de-verbo-dei-liber-3-caput-6-047.md
- Latin: agent/mose-scribe--mwp7hse4, commit 3401767 (PDF 204-206, printed pp. 181-183)
- Reviewer: Charles (Claude critic), backup critic, 2026-12-13

## Verdict: PASS

No finding affects the meaning. Finding 1 is a non-blocking STYLE.md l.71 point: a pure letter slip (a syllable doubled at a line break), which leaves the English word unchanged. Under the line I drew for 042-044, form and sense misprints need a note before PASS, and pure letter slips get a non-blocking request, as with *obscutiora* etc. in 043 and *athæos* in Ps 148. The translation is otherwise accurate and complete.

## Block-for-block check

blockcheck.py: Latin 36 blocks, English 36 blocks, MATCH. Note [^1] appears exactly twice. The header comment stands before the H1 in both files. I read every block pair against the Latin.

## Latin against the scan

I compared the text layer of PDF 204-206 with the Latin file, and checked the page image of p. 182:

- (i) p. 182 right: "in VII Synodo, qui præfuerunt etiam Legati": confirmed. *qui* has no antecedent that construes, so it is a misprint for *cui*, as in the sentences on the VI and VIII Synods. It is translated by the sense, "over which", and note 1 records it. Correct under l.71.
- (j) p. 182 left: "cui Cornelius, Papa præerat" and "quæstio de Anabaptismo": confirmed. The stray comma does not touch the English. "Anabaptism" follows GLOSSARY.md (*Anabaptismus*, III, 6), and the next clause, "they were not to be rebaptized", makes the sense plain. It stands.
- p. 182 left: "per episto-/tolam": confirmed in the text layer (see finding 1).

No Scripture is quoted in this chapter. The references are given in the house form.

## Findings

1. **Non-blocking (STYLE.md l.71): a note is wanted, but the unit is not held for it.** Block 14.
   - Latin: *totum Concilium per epistotolam a Sylvestro confirmationem petiit*. The print has "episto-/tolam", a doubled syllable across the line end.
   - English: "asked confirmation from Sylvester by an epistle", which translates it by the sense, with no note.
   - Problem: the same as *miracuculorum* in 046. The English header names 'epistotolam' among oddities that "do not touch the English", but l.71 requires a note for every misprint translated by the sense, and the header comment is not seen by readers.
   - Fix: add a marker on "epistle" and "Translator's note: the print has *epistotolam,* a misprint for *epistolam* (epistle)."
