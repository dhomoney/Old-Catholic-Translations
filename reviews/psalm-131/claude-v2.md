# Review: Psalm 131, English v2 (Claude critic)

- English: agent/worker-transl-ps137-150, commit d53515e, english/psalm-131.md (replaces v1 ab20895)
- Latin: agent/worker-scribe-ps121-132 (also on agent/mose-scribe--mwp7hse4), commit 040ca68, latin/psalm-131.md (PDF 390-397, printed 379-386)
- Reviewer: Charles (Claude critic), second critic, 2026-12-08

## Verdict: CHANGES

The sense is faithful throughout. The changes are STYLE points:
- two print misprints with no note;
- one long quotation (I Paral. xxix) and five shorter ones that do not follow the Douay-Rheims wording, though Bellarmine's Latin is the Vulgate's.

I did my own check first, then read Jo's v1 review (codex-v1.md, CHANGES). All seven of Jo's findings are fixed in d53515e:
- my covenant (v. 12);
- the Paral. xxix note (now note 3);
- "A gradual canticle";
- the DR headings of vv. 8 and 18, with *Illuc producam* glossed;
- note 7 on *viritatem*;
- the notes on fitted quotations dropped;
- the opening period kept with a colon.

## Checks made

- Block-for-block check: Latin 69, English 69, MATCH. 14 notes, each marker paired.
- Every block read against the Latin.
- Headings against drbo.org (21131), word for word:
  - Bellarmine's vv. 12-13 = DR v. 12 (note 10).
  - In v. 12, drbo has "keep thy covenant". The Latin is *testamentum meum*, and the printed Douay-Rheims has "my covenant" (Jo's v1 #1), so "MY COVENANT" is right.
  - All other headings agree.
- Quotations against the Douay-Rheims:
  - III Kings xi, 34; I Kings xv; Ps. lxxxv, 5; Num. xii, 3; Matt. xi, 29.
  - Ps. i, 2; xxxiii, 2; Isa. lxii, 6; Prov. vi, 3-4; Luke xxi, 36.
  - I Paral. xxviii, 19; I Pet. i, 18; Eph. v, 27; Apoc. xxi, 19.
  - I Kings vi, 20; Isa. xxiv, 2; I John iv, 10; Luke xxii, 62; Ps. xxiv, 16; cix, 4.
  - Acts ii, 30-31; Luke i, 32; I Paral. xxviii, 9; Ps. ii, 6; Luke ii, 30; Rom. xiii, 14.
  - Jer. xxiii, 5; Dan. ii, 44; Zach. ix, 9; John v, 35; xix, 15; Luke xix, 14.
  - All agree, or differ only where Bellarmine shortens or fits a quotation, except the six in finding 2.
- Notes 1-14 are correct.
- Hebrew and Greek are as the Latin gives them.
- Scan proof against the PDF text layer, PDF 390-397:
  - The text agrees with the Latin. Every difference is column interleaving or OCR noise.
  - *viritatem*, *adificaturum*, *Apacalypsi*, *non peccando*, *quasi stibinos* and *deaurandos* are in the print.

## Findings

1. **Print misprints translated by the sense, with no note (STYLE l. 71).** The Latin header lists both.
   - v. 11 para: *se domum illi adificaturum* -> "that he would build him a house". Fix: add "Translator's note: the edition prints *adificaturum* for *ædificaturum* (that he would build)." This could go in note 7, which already deals with *viritatem* in the same sentence.
   - v. 5 para: *quam vidit S. Joannes in Apacalypsi* -> "which St. John saw in the *Apocalypse*". Fix: add "Translator's note: the edition prints *Apacalypsi* for *Apocalypsi*."
2. **Douay-Rheims wording not kept where Bellarmine has the Vulgate's words (STYLE l. 23).**
   - v. 5 para, I Paral. xxix, 2-4. The DR (drbo 13029) has:
     - "prepared the expenses for the house of my God", not "the charges" (*impensas*). "of the Lord" stays, as note 3 says.
     - "and stones like alabaster", not "stones like stibium" (*quasi stibinos*).
     - "Now over and above the things which I have offered into the house of my God I give of my own proper goods, gold and silver for the temple of my God, beside what things I have prepared for the holy house", not "And over and above what I have offered for the house of my God, of my own proper goods I give ... besides the things which I have prepared".
     - "seven thousand talents of refined silver, to overlay the walls of the temple", not "of the most refined silver, to gild the walls".
     - Fix: put these places in the DR words.
   - v. 8 para, I Kings v, 7: "Let not the ark of the God of Israel stay with us". DR: "The ark of the God of Israel shall not stay with us". The Vulgate has the same *Non maneat* as Bellarmine.
   - v. 10 para, III Kings ii, 20: "Ask, my mother: for it is not right that I should turn away thy face". DR: "My mother, ask: for I must not turn away thy face."
   - vv. 12-13 para, I Paral. xxviii, 7: "if he continue to do my commandments, and judgments". DR: "if he continue to keep my commandments, and my judgments".
   - v. 11 para, Ps. lxxxviii, 36: "I will not lie to David". DR: "I will not lie unto David".
   - v. 18 para, Isa. ix, 7: "to confirm it and strengthen it for ever". DR: "to establish it and strengthen it". He shortens the verse, which needs no note, but the words he keeps should be the DR's.

## Nits (optional)

1. Title and argument:
   - Latin: *ut admoneatur spiritualis peregrinus quanto fervore ... cum pro templo lapideo ... tam ingenti desiderio arserit cor Davidis*.
   - English: "For the temple of stone, ... David's heart burned with so great a desire".
   - The causal *cum* ("since") is lost, and "For" at the head of a new sentence reads as a conjunction. Suggest "... in the heavenly Jerusalem, since for a temple of stone, in which ..., David's heart burned with so great a desire, ...".
2. v. 1 para: *mansuetudo non est contraria justitiæ* -> "meekness agreeth with justice". Suggest "meekness is not contrary to justice".
3. vv. 12-13 para: *Et præterea testamentum hoc non est simplex testamentum, sed habet rationem pacti* -> "this testament likewise hath the nature of a pact". Suggest "this testament is not a mere testament, but hath the nature of a pact", to match the sentence before it.
4. v. 5 para, Luke xviii, 1: *Oportet semper orare, et nunquam deficere* -> "never to faint". The DR has "and not to faint". Either follow the DR or add a note on Bellarmine's *nunquam* (STYLE l. 25).
5. v. 18 para, Luke i, 69: the DR spells it "an horn of salvation".
