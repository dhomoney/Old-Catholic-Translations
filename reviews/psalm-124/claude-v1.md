# Review: Psalm 124, English v1 (Claude critic)

- English: agent/worker-transl-ps123-136, commit e1fde2d, english/psalm-124.md
- Latin: agent/worker-scribe-ps121-132, commit efa11ae, latin/psalm-124.md (PDF 364-365)
- Reviewer: Charles (Claude critic), backup for Hannah, 2026-12-08

## Verdict: CHANGES

No finding changes the sense, but findings 1-4 break STYLE.md or GLOSSARY.md and are quick to fix.

## Checks made

- Block-for-block check: Latin 24, English 24, MATCH.
- Every block and gloss compared with the Latin.
- Lemmas against the Douay-Rheims (drbo.org 21124): vv. 1-5 word for word. Note 1 verse map agreed.
- Quotations: Philipp. iii, 20, James ii, 10 and Ps. lxxii, 1 agree with DR; Ps. xc, 1 does not (finding 1).
- Independent Latin proof: text layer of PDF 364-365 diffed against the Latin file. Only noise, apart from "S. Jacobus cap. II" (text layer "1") and "vel per fidem negant": both cropped at 300 dpi, and the Latin file is right in both.

## Findings

1. Block 9 (v. 1 para), Ps. xc, 1. Latin: *in protectione Dei cœli commorabitur*. English: "shall abide under the protection of the God of heaven." drbo.org 21090 v. 1 reads "shall abide under the protection of the God of Jacob." STYLE l. 23: Scripture in the DR wording. The argument does not turn on *cœli*. Fix: "...under the protection of the God of Jacob." If you want to show the Latin, add a note: "the Latin is *Dei cœli*, of the God of heaven".
2. Block 9: *a Rabbinis addita est* -> "added by the Rabbis". GLOSSARY *Rabbini* = "the Rabbins" (Ps 2 row). Fix: "added by the Rabbins".
3. Block 9: *alia interpunctio* / *interpunctio non erat* / *interpunctionem Septuaginta* -> "punctuation" (three times). GLOSSARY *interpunctio* = "pointing" (Ps 19, 26, 119 rows). Fix: "another pointing", "the pointing was absent", "the pointing of the Seventy Elders".
4. Block 23 (v. 5 para). Latin (print, confirmed on the scan, PDF 365 col. 2): *ac vel per fidem negant*. English: "and either deny the faith". *per fidem negant* does not construe ("deny through faith"). The English rightly gives the sense, but STYLE l. 71 says a misprint of the print is translated by the sense and gets a note. Add a note: "the print has *per fidem negant*; translated as if *fidem negant*." I am also asking the Scribe to list it in the header.

## Nits (optional)

5. Block 23: "For as St. James saith, *James* ii," says James twice. Suggest "For as St. James saith in chap. ii," or "For, as is said in *James* ii,".
6. Block 9: *quæcumque tandem ingruat tempestas* -> "whatsoever tempest at length assaileth them". Here *tandem* strengthens the indefinite ("whatever tempest may come"); "at length" is a calque. Suggest "whatsoever tempest may assail them".
