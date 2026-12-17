#!/usr/bin/env python3
"""Build the site (HTML) and books (EPUB, PDF) from latin/ and english/ Markdown.

Usage: scripts/build.py [--src DIR] [--out DIR]
  --src  folder holding latin/ and english/ (default: repo root)
  --out  output folder (default: _build; never committed)
Needs: pandoc. PDF: xelatex, else weasyprint. Reviews are never published.

Heading rule (units of a multi-chapter work). The listing, page title and book chapter title of a
unit are its H1. If several units of one work share the same H1 (the work or section title repeated
in every file), the unit's own chapter heading is used instead: the first heading of level 4 or
deeper that comes before the body text ("#### CHAPTER VI. ..."), which is then not repeated in the
body. A "(continued)" heading borrows the full chapter title from the unit before it. Units that still
share a title are told apart by the printed paragraph numbers ("nn. 14-23") or else "part N".
Grouping in the listing and the books comes from the file name (GROUP_RULES below).
"""
import argparse, html, re, shutil, subprocess, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SITE = "Old Catholic Translations"
LICENCE = ('Translation &copy; its translators, licensed '
           '<a href="https://creativecommons.org/licenses/by/4.0/">CC BY 4.0</a>. ')
# Works: slug -> metadata. "bellarmine-psalms" is the flat latin/psalm-NNN.md series;
# every other work lives in latin/<slug>/<unit>-NNN.md. An unknown slug gets defaults.
WORKS = {
    "bellarmine-psalms": dict(title="Bellarmine on the Psalms", author="St. Robert Bellarmine",
                              source="St. Robert Bellarmine, Opera Omnia"),
    "bellarmine-controversiae": dict(title="Bellarmine on the Controversies of the Christian Faith",
                                     author="St. Robert Bellarmine",
                                     source="St. Robert Bellarmine, Disputationes de controversiis christianae fidei (Opera omnia, ed. Fèvre)"),
    "liguori-theologia-moralis": dict(title="Liguori, Moral Theology", author="St. Alphonsus Liguori",
                                      source="St. Alphonsus Liguori, Theologia moralis (Marietti, Turin, 1879)"),
    "liguori-homo-apostolicus": dict(title="Liguori, Homo apostolicus", author="St. Alphonsus Liguori",
                                     source="St. Alphonsus de Liguori, Homo apostolicus instructus ad audiendas confessiones (Paris, Godbert, 1837), from the archive.org OCR text only; no page scan, so the Latin is not proofed against an image"),
    "suarez-de-gratia": dict(title="Suárez, On Grace (De gratia)", author="Francisco Suárez, S.J.",
                             source="Francisci Suarez e Societate Jesu Opera omnia, ed. Carolus Berton, tomus septimus (Paris, Vivès), from the archive.org OCR text only; no page scan, so the Latin is not proofed against an image"),
}
PSALMS = "bellarmine-psalms"


def roman(n):
    out = ""
    for v, r in ((10, "X"), (9, "IX"), (5, "V"), (4, "IV"), (1, "I")):
        while n >= v:
            out, n = out + r, n - v
    return out


FRONT = "Front matter"
# Grouping by file name: work slug -> [(regex on the file stem, label or function of the match)].
# A unit that matches no rule is listed without a group heading. First match wins.
GROUP_RULES = {
    "bellarmine-controversiae": [
        (r"^(epistola|ad-lectorem|admonitio|praefatio)", FRONT),
        (r"^de-verbo-dei-liber-(\d+)-",
         lambda m: f"Of the Word of God, Book {roman(int(m[1]))}"),
        (r"^de-christo-praefatio", "Of Christ"),
        (r"^de-christo-liber-(\d+)-", lambda m: f"Of Christ, Book {roman(int(m[1]))}"),
    ],
    "liguori-theologia-moralis": [
        (r"^(monitum|dedicatio)", FRONT),
        (r"^tractatus-(\d+)-",
         lambda m: {1: "Book I, Tract I: Of conscience"}.get(int(m[1]), f"Tract {roman(int(m[1]))}")),
        (r"^dissertatio", "Dissertation on the moderate use of the probable opinion"),
    ],
    "suarez-de-gratia": [
        (r"^prolegomenon-(\d+)-",
         lambda m: {1: "The First Prolegomenon: Of the things required for formal liberty and free use"}
         .get(int(m[1]), f"Prolegomenon {roman(int(m[1]))}")),
    ],
}


def group_of(work, stem):
    for rx, lab in GROUP_RULES.get(work, []):
        m = re.match(rx, stem)
        if m:
            return lab(m) if callable(lab) else lab
    return None


def work_meta(slug):
    w = dict(title=slug.replace("-", " ").title(), author="", source="the cited edition")
    w.update(WORKS.get(slug, {}))
    return w


def credit_html(slug):
    return LICENCE + "Latin text from " + html.escape(work_meta(slug)["source"]) + "."


def credit_md(slug):
    return "Translation licensed CC BY 4.0. Latin text from " + work_meta(slug)["source"] + "."


EDITOR = re.compile(r"\(\\?\*\)\s*\[Editor's note")


def editor_split(text):
    """(label, body) of an editor's-note block: '(*) [Editor's note, X] body'."""
    m = re.match(r"\(\\?\*\)\s*\[([^\]]*)\]\s*(.*)", text, re.S)
    return (m.group(1), m.group(2)) if m else ("Editor's note", text)


def parse(path):
    """Return (title, blocks). A block is (kind, text); kinds:
    page (<!-- p. N ... --> marker), heading (## ; "heading3".."heading6" for ### to ######), margin ([Margin: ...]),
    verse (starts with **), para. Other <!-- comments --> are dropped."""
    text = path.read_text(encoding="utf-8").strip()
    # header comments may precede the H1; page markers stay
    text = re.sub(r"\A(?:<!--(?!\s*p\. ).*?-->\s*)+", "", text, flags=re.S)
    title = None
    m = re.match(r"#\s+(.+)\n", text + "\n")
    if m:
        title, text = m.group(1).strip(), text[m.end():]
    blocks = []
    for raw in re.split(r"\n\s*\n", text):
        raw = raw.strip()
        if not raw:
            continue
        c = re.fullmatch(r"<!--(.*?)-->", raw, re.S)
        if c:
            pm = re.match(r"\s*p\.\s*(\d+)", c.group(1))
            if pm:
                blocks.append(("page", "p. " + pm.group(1)))
            continue
        raw = re.sub(r"<!--.*?-->", "", raw, flags=re.S).strip()  # inline comments
        raw = re.sub(r"\s*\n\s*", " ", raw)
        if not raw:
            continue
        fn = re.match(r"\[\^([^\]]+)\]:\s*(.*)", raw, re.S)
        if fn:
            blocks.append(("note", (fn.group(1), fn.group(2).strip())))
        elif EDITOR.match(raw):
            blocks.append(("editor", raw))
        elif re.match(r"#{2,6} ", raw):
            lvl = len(raw) - len(raw.lstrip("#"))
            blocks.append(("heading" if lvl == 2 else f"heading{lvl}", raw[lvl:].strip()))
        elif raw.startswith("[Margin:"):
            blocks.append(("margin", re.sub(r"^\[Margin:\s*|\]$", "", raw).strip()))
        elif raw.startswith("**"):
            blocks.append(("verse", raw))
        else:
            blocks.append(("para", raw))
    return title, blocks


def md_inline(s):
    """Minimal inline Markdown (*em*, **strong**) to HTML."""
    s = s.replace("\\*", "\x00").replace("(*)", "(\x00)")  # literal asterisks stay literal
    s = html.escape(s, quote=False)
    s = re.sub(r"\[\^([^\]]+)\]", r'<sup><a id="r-\1" href="#fn-\1">[\1]</a></sup>', s)
    s = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", s)
    return re.sub(r"\*(.+?)\*", r"<em>\1</em>", s).replace("\x00", "*")


# Reader's choice of view on unit pages: Latin, English or both side by side. Stored in localStorage
# ("view"); without JavaScript the switch stays hidden and both columns show.
VIEW_JS = ("try{var v=localStorage.getItem('view');if(v!='la'&&v!='en')v='both';"
           "document.documentElement.dataset.view=v}catch(e){}"
           "document.addEventListener('DOMContentLoaded',function(){var s=document.querySelector('.viewswitch');"
           "if(!s)return;s.hidden=false;function set(v){document.documentElement.dataset.view=v;"
           "try{localStorage.setItem('view',v)}catch(e){}"
           "s.querySelectorAll('button').forEach(function(b){b.setAttribute('aria-pressed',b.dataset.v==v)})}"
           "s.addEventListener('click',function(e){var b=e.target.closest('button');if(b)set(b.dataset.v)});"
           "set(document.documentElement.dataset.view||'both')})")
SWITCH = ('<div class="viewswitch" role="group" aria-label="Show" hidden><span>Show</span>'
          '<button type="button" data-v="la" aria-pressed="false">Latin</button>'
          '<button type="button" data-v="both" aria-pressed="true">Side by side</button>'
          '<button type="button" data-v="en" aria-pressed="false">English</button></div>')


def page(title, body, work=PSALMS, depth=0, switch=False):
    up = "../" * depth
    return (f'<!doctype html><html lang="en"><head><meta charset="utf-8">'
            f'<meta name="viewport" content="width=device-width,initial-scale=1">'
            f'<title>{html.escape(title)}</title><link rel="stylesheet" href="{up}site.css">'
            f'{"<script>" + VIEW_JS + "</script>" if switch else ""}</head>'
            f'<body><a class="skip" href="#main">Skip to content</a>'
            f'<main id="main">{body}<footer>{credit_html(work)}</footer></main></body></html>')


def load_unit(lp, ep, work, label, fallback_title):
    """Pair one Latin file with its English file. Returns a unit dict, or None."""
    if not ep.exists():
        print(f"skip {lp.name}: no english file", file=sys.stderr)
        return None
    lt, lb = parse(lp)
    et, eb = parse(ep)
    notes = [t for k, t in eb if k == "note"]  # translator's footnotes (English only)
    lb = [b for b in lb if b[0] != "note"]
    eb = [b for b in eb if b[0] != "note"]
    paired = [k for k, _ in lb] == [k for k, _ in eb]
    if not paired:
        print(f"WARNING {lp.name}: Latin and English blocks do not match "
              f"({len(lb)} vs {len(eb)}); showing unpaired", file=sys.stderr)
    return dict(work=work, slug=lp.stem, label=label, ltitle=lt or fallback_title,
                etitle=et or label or fallback_title, lat=lb, eng=eb, paired=paired, notes=notes,
                depth=0 if work == PSALMS else 1)


def collect(src):
    """The Psalms: flat latin/psalm-NNN.md files."""
    out = []
    for lp in sorted((src / "latin").glob("psalm-*.md")):
        num = int(re.search(r"(\d+)", lp.stem).group(1))
        u = load_unit(lp, src / "english" / lp.name, PSALMS, f"Psalm {num}", f"Psalmus {num}")
        if u:
            u["num"] = num
            out.append(u)
    return out


def _unit_order(path):
    """Sort key: the unit number ending the file name; unnumbered files go last, by name."""
    m = re.search(r"-(\d+)$", path.stem)
    return (int(m.group(1)) if m else float("inf"), path.name)


def collect_works(src):
    """List of (work slug, units) in reading order: the Psalms first, then each latin/<work>/."""
    works = []
    psalms = collect(src)
    if psalms:
        works.append((PSALMS, psalms))
    for d in sorted(p for p in (src / "latin").iterdir() if p.is_dir()):
        units = []
        for lp in sorted(d.glob("*.md"), key=_unit_order):  # trailing number = printed order
            u = load_unit(lp, src / "english" / d.name / lp.name, d.name, None, lp.stem)
            if u:
                u["label"] = u["etitle"]
                units.append(u)
        if units:
            derive_titles(units)
            for u in units:
                u["group"] = group_of(d.name, u["slug"])
            works.append((d.name, units))
    return works


CONT = re.compile(r"\s*\((continued|continuatio)\)\s*$", re.I)
KEY = re.compile(r"^(CHAPTER|CHAP\.|CAPUT|CAP\.)\s+[IVXLC\d]+\.?$", re.I)
NUM = re.compile(r"^\**(\d{1,3})\.\**\s")


def _first_chapter_heading(blocks):
    """Index of the first heading of level 4 or deeper before the body text, else None."""
    for i, (k, _) in enumerate(blocks):
        if k in ("para", "verse", "margin", "note", "editor"):
            return None
        if k.startswith("heading") and int(k[7:] or 2) >= 4:
            return i
    return None


def _numbers(u):
    ns = [int(m.group(1)) for k, t in u["eng"] if k in ("para", "verse") and (m := NUM.match(t))]
    if not ns:
        return None
    a, b = min(ns), max(ns)
    return f"n. {a}" if a == b else f"nn. {a}\u2013{b}"


def derive_titles(units):
    """Give every unit of one work its own listing/page/book title (see the heading rule above)."""
    for lang, tkey, bkey in (("en", "etitle", "eng"), ("la", "ltitle", "lat")):
        # 1. a title shared by several units is replaced by the unit's own chapter heading
        counts = {}
        for u in units:
            counts[u[tkey].casefold()] = counts.get(u[tkey].casefold(), 0) + 1
        for u in units:
            i = _first_chapter_heading(u[bkey]) if counts[u[tkey].casefold()] > 1 else None
            if i is not None:
                u["_" + tkey] = u[bkey][i][1]
                u["_cut" + lang] = i
            else:
                u["_" + tkey] = u[tkey]
        # 2. "(continued)" -> a bare chapter key borrows the full title; the rest drop the marker
        seen = []
        for u in units:
            t = CONT.sub("", u["_" + tkey]).strip()
            if KEY.match(t):
                full = [b for b in seen if b.upper().startswith(t.rstrip(".").upper() + ".") and len(b) > len(t)]
                t = full[-1] if full else t
            u["_b" + tkey] = t
            seen.append(t)
        # 3. a continuation of a longer opening title ("X, OR Y" ... "X (continued)") shares one base
        bases = {u["_b" + tkey] for u in units}
        for u in units:
            b = u["_b" + tkey]
            short = [x for x in bases if len(x) >= 10 and len(x) < len(b) and b.startswith(x)
                     and not b[len(x)].isalnum()]
            if short:
                u["_b" + tkey] = max(short, key=len)
    # 4. units still sharing a base get the printed paragraph numbers, else "part N"
    count = {}
    for u in units:
        count[u["_betitle"].casefold()] = count.get(u["_betitle"].casefold(), 0) + 1
    ordinal = {}
    for u in units:
        key = u["_betitle"].casefold()
        ordinal[key] = ordinal.get(key, 0) + 1
        suffix = ""
        if count[key] > 1:
            suffix = _numbers(u) or f"part {ordinal[key]}"
        for tkey in ("etitle", "ltitle"):
            if suffix:
                u[tkey] = f"{u['_b' + tkey].rstrip('.')} ({suffix})"
            else:  # unique: keep the title as printed, "(continued)" included
                u[tkey] = u["_" + tkey]
        u["label"] = u["etitle"]
        # 5. a chapter heading that became the title is not repeated in the body
        ie, il = u.pop("_cuten", None), u.pop("_cutla", None)
        if u["paired"] and ie is not None and ie == il:
            del u["eng"][ie], u["lat"][il]


def block_html(kind, text):
    if kind == "editor":
        label, body = editor_split(text)
        return (f'<p class="editor"><span class="lbl">{md_inline(label)}</span> '
                f'{md_inline(body)}</p>')
    t = md_inline(text)
    if kind.startswith("heading"):
        n = int(kind[7:] or 2)
        return f"<h{n}>{t}</h{n}>"
    return {"margin": f'<p class="margin">{t}</p>',
            "verse": f'<p class="verse">{t}</p>'}.get(kind, f"<p>{t}</p>")


def unit_html(p, prev, nxt):
    if p["paired"]:
        rows = ""
        for (k, l), (_, e) in zip(p["lat"], p["eng"]):
            if k == "page":
                rows += f'<div class="pg">{html.escape(l)}</div>'
            else:
                rows += (f'<div class="row {k}"><div lang="la">{block_html(k, l)}</div>'
                         f'<div lang="en">{block_html(k, e)}</div></div>')
    else:  # unpaired fallback: whole texts in two columns
        col = lambda bl: "".join(block_html(k, t) for k, t in bl if k != "page")
        rows = (f'<div class="row"><div lang="la">{col(p["lat"])}</div>'
                f'<div lang="en">{col(p["eng"])}</div></div>')
    up = "../" * p["depth"]
    def step(u, cls, hint):
        if not u:
            return ""
        return (f'<a class="{cls}" href="{u["slug"]}.html"><span class="hint">{hint}</span> '
                f'<span class="name">{html.escape(u["label"])}</span></a>')
    nav = ('<nav class="pager" aria-label="Pages">' + step(prev, "prev", "&larr; Previous")
           + f'<a class="home" href="{up}index.html#{p["work"]}">Contents</a>'
           + step(nxt, "next", "Next &rarr;") + "</nav>")
    cols = ('<div class="cols" aria-hidden="true"><span>Latin</span><span>English</span></div>')
    head = (f'<h1><span class="t-en">{html.escape(p["etitle"])}</span>'
            f'<span class="t-la" lang="la">{html.escape(p["ltitle"])}</span></h1>'
            f'<p class="sub" lang="la">{html.escape(p["ltitle"])}</p>')
    notes = ""
    if p["notes"]:
        notes = ('<section class="notes"><h2>Translator\'s notes</h2><ol>' + "".join(
            f'<li id="fn-{html.escape(i)}">[{html.escape(i)}] {md_inline(t)} '
            f'<a href="#r-{html.escape(i)}">&uarr;</a></li>' for i, t in p["notes"]) + "</ol></section>")
    return page(p["etitle"], nav + head + (SWITCH if p["paired"] else "") + f'<section class="pair">{cols}{rows}</section>' + notes + nav,
                p["work"], p["depth"], switch=p["paired"])


def pandoc(*args):
    subprocess.run(["pandoc", *args], check=True)


def _unique_notes(p, n):
    """Prefix footnote labels with the unit's position so labels stay unique in a book."""
    ren = lambda t: re.sub(r"\[\^([^\]]+)\]", rf"[^u{n}-\1]", t)
    q = dict(p)
    q["eng"] = [(k, ren(t)) for k, t in p["eng"]]
    q["notes"] = [(f"u{n}-{i}", ren(t)) for i, t in p["notes"]]
    return q


def md_block(kind, text, latin, shift=0):
    """Stacked-book Markdown for one block; Latin is set as a block quote.
    shift pushes headings down when the unit sits under a group heading."""
    if kind == "page":
        return f"*— {text} —*" if latin else ""
    if kind.startswith("heading"):
        n = min(int(kind[7:] or 2) + shift, 6)
        return "#" * n + " " + text if not latin else f"*{text}*"
    if kind == "margin":
        return f"*[{text}]*"
    if kind == "editor":
        label, body = editor_split(text)
        t = f"**{label}.** {body}".replace("(*)", "(\\*)").replace("(\\\\*)", "(\\*)")
        return ("> " + t) if latin else t
    if re.match(r"\(\d+\) ", text):  # footnote line "(7) 1. 2. q. ..." must not become nested lists
        text = "\\" + text
    return ("> " + text) if latin else text


def book_md(units, work=PSALMS):
    meta = work_meta(work)
    units = [_unique_notes(p, n) for n, p in enumerate(units, 1)]
    parts = [f"---\ntitle: {meta['title']}\nsubtitle: Latin and English\n"
             f"author: {meta['author']}\nlang: en\n---\n\n{credit_md(work)}\n"]
    group = None
    for p in units:
        shift = 1 if p.get("group") else 0  # a unit under a group heading sits one level lower
        if p.get("group") != group:
            group = p.get("group")
            if group:
                parts.append(f"\n# {group}\n")
        parts.append(f"\n{'#' * (1 + shift)} {p['etitle']}\n")
        if p["paired"]:  # stacked Latin-then-English; long blocks may break across pages
            for (k, l), (_, e) in zip(p["lat"], p["eng"]):
                if k == "page":
                    parts.append(md_block(k, l, True) + "\n")
                elif k.startswith("heading"):
                    parts.append(md_block(k, e, False, shift) + "\n\n" + md_block(k, l, True) + "\n")
                else:
                    parts.append(md_block(k, l, True) + "\n\n" + md_block(k, e, False) + "\n")
        else:
            for blocks, latin in ((p["lat"], True), (p["eng"], False)):
                parts += [md_block(k, t, latin) + "\n" for k, t in blocks if k != "page"]
        for i, t in p["notes"]:
            parts.append(f"[^{i}]: {t}\n")
    return "\n".join(x for x in parts if x) + "\n"


def build_books(work, units, out):
    b = out / "books"; b.mkdir(exist_ok=True)
    md = b / f"{work}.md"
    md.write_text(book_md(units, work), encoding="utf-8")
    pandoc(str(md), "--toc", "-o", str(out / "site" / f"{work}.epub"))
    pdf = out / "site" / f"{work}.pdf"
    try:
        pandoc(str(md), "--pdf-engine=xelatex", "--toc",
               "-V", "mainfont=FreeSerif", "-V", "geometry:margin=2.2cm", "-o", str(pdf))
    except (subprocess.CalledProcessError, FileNotFoundError) as e:
        print(f"xelatex PDF failed ({e}); trying weasyprint", file=sys.stderr)
        pandoc(str(md), "--toc", "-s", "--pdf-engine=weasyprint",
               "--css", str(ROOT / "site-assets" / "style.css"), "-o", str(pdf))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--src", default=str(ROOT))
    ap.add_argument("--out", default=str(ROOT / "_build"))
    a = ap.parse_args()
    src, out = Path(a.src), Path(a.out)
    shutil.rmtree(out, ignore_errors=True)
    (out / "site").mkdir(parents=True)
    for css in ("style.css", "site.css"):
        shutil.copy(ROOT / "site-assets" / css, out / "site" / css)

    works = collect_works(src)
    sections = toc = ""
    for work, units in works:
        meta = work_meta(work)
        for i, u in enumerate(units):
            d = out / "site" / (work if u["depth"] else "")
            d.mkdir(parents=True, exist_ok=True)
            (d / f"{u['slug']}.html").write_text(
                unit_html(u, units[i-1] if i else None,
                          units[i+1] if i + 1 < len(units) else None), encoding="utf-8")
        kind = "psalms" if work == PSALMS else "units"
        links, group, open_ul = "", object(), False
        for u in units:  # a new group heading (and list) whenever the unit's group changes
            if u.get("group") != group:
                group = u.get("group")
                links += "</ul>" if open_ul else ""
                links += (f'<h3 class="grp">{html.escape(group)}</h3>' if group else "") + f'<ul class="idx {kind}">'
                open_ul = True
            links += (f'<li><a href="{(work + "/") if u["depth"] else ""}{u["slug"]}.html">'
                      f'{html.escape(u["label"])}</a></li>')
        links += "</ul>" if open_ul else ""
        title = html.escape(meta["title"])
        toc += f'<li><a href="#{work}">{title}</a></li>'
        downloads = "".join(
            f'<a class="btn" href="{work}.{ext}" aria-label="Download {title} as {name}">'
            f'{name} <span aria-hidden="true">&darr;</span></a>'
            for ext, name in (("pdf", "PDF"), ("epub", "EPUB")))
        sections += (f'<section class="work" id="{work}"><h2>{title}</h2>'
                     f'<p class="dl"><span>Download the whole work:</span> {downloads}</p>'
                     f'{links}'
                     f'<p class="top"><a href="#main">Back to top</a></p></section>')
    if toc:
        toc = f'<nav class="toc" aria-label="Works"><p>Works</p><ul>{toc}</ul></nav>'
    body = (f'<header class="masthead"><h1>{SITE}</h1><p class="sub">English translations of old Catholic texts, '
            f'with the Latin beside them.</p></header>' + toc
            + (sections or "<p>The first texts are in preparation.</p>"))
    (out / "site" / "index.html").write_text(page(SITE, body), encoding="utf-8")

    if works:
        if not shutil.which("pandoc"):
            sys.exit("pandoc not found")
        for work, units in works:
            build_books(work, units, out)
    print(f"built {sum(len(u) for _, u in works)} unit(s) in {len(works)} work(s) into {out}")


if __name__ == "__main__":
    main()
