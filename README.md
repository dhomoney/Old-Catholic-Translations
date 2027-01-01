+JMJ+

# Old Catholic Translations

English translations of old Catholic texts, made from the original Latin, with the Latin printed beside the English so that every line can be checked.

*Dedicated to Jesus, Mary and Joseph, the Holy Family.*

## Why you can trust these translations

Most free translations of old Catholic works are made once and published. These are made, checked, revised and checked again before a reader ever sees them. Every unit published here has been:

- **proofread against the printed page.** The Latin we translate from is cleaned from a scan, then read word by word against zoomed images of the pages;
- **translated into traditional English from that Latin alone,** with a fixed glossary so one Latin term always gets one English rendering;
- **checked by two independent AI reviewers from different makers,** and published only when both pass the very same version.

Nothing is published on one reviewer's say-so, and every review report is kept in this repository for anyone to read (more than 450 review files as of 2 December 2026). Some units went through five rounds of review before both reviewers passed them.

## Works

Site: <https://dhomoney.github.io/Old-Catholic-Translations/>. Each unit is published with the cleaned Latin text beside the English, and each work has its own PDF and EPUB book.

| Work | Finished so far | Book |
|---|---|---|
| St. Robert Bellarmine, *Explanatio in Psalmos* | Psalms 1–150 | [PDF](https://dhomoney.github.io/Old-Catholic-Translations/bellarmine-psalms.pdf) · [EPUB](https://dhomoney.github.io/Old-Catholic-Translations/bellarmine-psalms.epub) |
| St. Robert Bellarmine, *Disputationes de controversiis christianae fidei* | Dedicatory epistle; Ad lectorem (second notice); Admonition on revision; Preface (parts 1 and 2); On the Word of God, book 1, chapters 1–20 (parts 6–25); book 2, chapters 1–16 (parts 26–41); book 3, chapters 1–10 (parts 42–51); book 4, chapters 1–12 (parts 52–63); On Christ (the Second General Controversy), preface and book 1, chapters 1–20 (parts 64–84); book 2, chapters 1–30 (parts 85–114); book 3, chapters 1–20 (parts 115–134); book 4, chapters 1–16; book 5, chapters 1–3 (parts 135–153) | [PDF](https://dhomoney.github.io/Old-Catholic-Translations/bellarmine-controversiae.pdf) · [EPUB](https://dhomoney.github.io/Old-Catholic-Translations/bellarmine-controversiae.epub) |
| St. Alphonsus Liguori, *Theologia moralis* | The author's notice to the reader (*Monitum*); dedication (second part); Tractate I, chapter 1 (part 3), chapter 2 (nn. 20–39), chapter 3 (nn. 40–54) and the Dissertation on the probable opinion, parts 1–8 (nn. 55–86) | [PDF](https://dhomoney.github.io/Old-Catholic-Translations/liguori-theologia-moralis.pdf) · [EPUB](https://dhomoney.github.io/Old-Catholic-Translations/liguori-theologia-moralis.epub) |
| St. Alphonsus Liguori, *Homo apostolicus* | Introduction and the author's end (*Finis auctoris*); Latin from OCR text only, not proofed against a scan | [PDF](https://dhomoney.github.io/Old-Catholic-Translations/liguori-homo-apostolicus.pdf) · [EPUB](https://dhomoney.github.io/Old-Catholic-Translations/liguori-homo-apostolicus.epub) |
| Francisco Suárez, *De gratia* (tome VII) | Prolegomenon I, chapter 1 (parts 1 and 2), chapter 2, nn. 1–15 (parts 3–5), chapter 3, nn. 1–16 (parts 6–8), chapter 4, nn. 1–22 (file parts 1–3 of chapter 4), chapter 5, nn. 1–28 (file parts 1–5 of chapter 5), and chapter 6, nn. 1–23 (file parts 1–3 of chapter 6); Latin from OCR text: parts 1–3 not proofed word by word against a scan (in parts 2 and 3, some doubtful places were checked on page images), the rest proofed word by word against page images | [PDF](https://dhomoney.github.io/Old-Catholic-Translations/suarez-de-gratia.pdf) · [EPUB](https://dhomoney.github.io/Old-Catholic-Translations/suarez-de-gratia.epub) |

The Psalms are complete. Current work is on Bellarmine's *Controversiae*, in order; the Liguori and Suárez works are paused, and their published units stay. The table above is kept up to date as units pass review.

- **Register:** traditional English (thee/thou), in the manner of the Douay-Rheims.
- **Scripture:** quoted in Douay-Rheims wording.
- **Editor's notes:** left out, except those named as needed reading keys; these stay, labelled as the editor's.
- **Source scans and raw-text sources** are kept locally and are not in this repository.

## How each unit is made

A unit is one natural piece of a work: a Psalm, a chapter, a part of a chapter. Every unit goes through the same steps, in this order.

### 1. Proofing the Latin against the scan

- The Latin is first cleaned from the scanned book. The scans' built-in text scrambles columns and contains errors, so it is never trusted as it stands.
- It is then proofread **word by word against zoomed images of the pages**. The proof note for each unit names the pages checked and confirms that every page image displayed. If a page image would not display, the unit is **held** until it can be checked; it is never passed on unchecked.
- A letter set in the wrong typeface (for example an italic *æ* in roman type) is transcribed as the letter the word requires, and the unit's header says so.
- A second proofreading follows. The first pilots showed that one proof is not enough: a first proof caught slips that would otherwise have been invisible (three in two early Psalms, one in the first Liguori unit), and then missed two more in the pilots. So the reviewer who checks the English also proofs the Latin against the scan, and a unit passes only with clean Latin.
- **The cleaned Latin is committed on its own, before any translation begins.** The translator therefore starts from a fixed, proofed text, and anyone can compare it with what was printed.
- Where a source exists only as machine-read text, with no scan to proof against, the Latin is checked against that text and the unit's header lists every emendation and doubt. Each such unit is marked in the table above and flagged in its reviews.

### 2. Translation

- The translator works from the cleaned Latin only, and does **not** consult any earlier English translation. The aim is to translate what the author wrote: nothing corrected, shortened, softened or expanded.
- The rules are written down in [`STYLE.md`](STYLE.md): traditional register, Douay-Rheims wording for Scripture, how quotations, Latin words discussed as words, and references are handled.
- Fixed renderings are recorded in [`GLOSSARY.md`](GLOSSARY.md): one Latin term, one English rendering, kept across the whole work (for example *justitia* is always "justice", never "righteousness", and *charitas* is always "charity", never "love"). The glossary has grown with each unit.
- **The English mirrors the Latin block for block.** Every heading, margin note, verse and paragraph in the English matches the Latin in the same order, and the page markers sit in the same places, so the two can be read side by side. The publishing build warns on any mismatch, and the reviewers check it too.

- **Titles and grouping on the site.** Each unit is listed by its own chapter title. The H1 of a file is the unit's title; if every file of a work repeats the same H1, the build uses the first chapter heading (`#### CHAPTER ...`) instead, and tells units of one chapter apart by their paragraph numbers (nn. 14–23). Units are grouped in the listing and the books by file name (front matter, book, tract, prolegomenon); the rules are in `GROUP_RULES` in `scripts/build.py`.

### 3. Two independent critics

- Every version of a translation goes to **two independent AI reviewers made by different companies,** so that one reviewer's habits and blind spots are not shared by the other. They work separately.
- Each reads the English against the proofed Latin, against `STYLE.md` and against `GLOSSARY.md`, and writes a report that ends in **PASS** or **CHANGES**, with numbered findings. They may compare the translation with the earlier English version to catch mistakes, even though the translator does not.
- If either reviewer finds a problem, the translator revises and the unit goes back to **both**. The unit is published only when **both reviewers pass the same version.** A pass on an older version does not count.
- If a primary reviewer is unavailable, a third reviewer from a different maker stands in, with the same rules.

### 4. When the critics disagree

Any disagreement between the reviewers, and anything doctrinally uncertain, is not settled by the machines. It goes to the editor, who decides. The editor also spot-checks batches, and reviewed the first unit of the whole project and the first unit of each new work (the "pilot") before the rest of that work went ahead.

### 5. Publishing

Only a unit that has passed all of the above goes onto the live site, <https://dhomoney.github.io/Old-Catholic-Translations/>. It is built from the Markdown files in this repository, together with the PDF and EPUB books. Latin and English are shown side by side, and the review reports stay in the repository.

## What we ask of a new work

Before a new work is begun, the scope is fixed: the author's own text, the whole work, in its printed order. A later editor's apparatus (notes, parallel versions, prefaces by others) is left out. A work is started only if the text is Latin, the edition is old enough to be free of copyright, and the content raises no doctrinal doubt; otherwise it waits for the editor's decision.

## Layout

- `latin/psalm-NNN.md`: the cleaned Latin of the Psalms; `latin/<work>/<unit>-NNN.md` for other works.
- `english/`: the English, with the same paths as `latin/`.
- `reviews/`: every reviewer's report, one folder per unit, one file per reviewer per version.
- `STYLE.md`, `GLOSSARY.md`: the translator's rules and fixed renderings, which the reviewers also read.
- `scripts/`, `site-assets/`: the build for the site and the books.

## Found a mistake?

We would like to hear of it. Open an issue on this repository and name the work, the unit and the line. Careful process makes mistakes rarer; it does not make them impossible.

## Licence

The translations and cleaned Latin text are licensed under [CC BY 4.0](LICENSE).
