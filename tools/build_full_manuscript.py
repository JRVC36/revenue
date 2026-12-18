#!/usr/bin/env python3
"""Build a single source-faithful, review-labeled reading copy of REVENUE.

The Markdown chapter files remain the editable source. This local build does not
merge the separate 1–17 editorial proposal, fetch Drive edits, or create audio.

    python3 tools/build_full_manuscript.py           # rebuild both copies
    python3 tools/build_full_manuscript.py --check   # verify without writing
"""
from __future__ import annotations

import argparse
import html
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SOURCE = ROOT / "manuscript"
OUTPUT = ROOT / "deliverables"
ACTS = {
    1: "Act One: The Threshold",
    9: "Act Two: The Weight of It",
    18: "Act Three: The Reckoning",
}
TITLE_RE = re.compile(r"^## Chapter (\d+): (.+)$", re.MULTILINE)
ITALIC_RE = re.compile(r"(?<!\*)\*([^*\n]+)\*(?!\*)")
STATUS = (
    "Revised local working copy for author review: Chapters 1–28. "
    "Prior versions of Chapters 9–13 had qualified primary approval; the new revisions "
    "remain under review except for specific author decisions recorded in the revision log. "
    "The separate 1–17 editorial proposal was "
    "not adopted wholesale, although some changes overlap. The documentary epilogue is a "
    "new draft for review. Drive snapshots predate the epilogue and may also have "
    "later edits or comments; there is no two-way synchronization."
)


def load_chapters(source: Path = SOURCE) -> list[dict]:
    """Reject gaps, duplicates, unexpected acts/headings, and unsupported markup."""
    found: dict[int, list[Path]] = {}
    for path in sorted(source.glob("[0-9][0-9]-*.md")):
        found.setdefault(int(path.name[:2]), []).append(path)
    if set(found) != set(range(1, 29)) or any(len(paths) != 1 for paths in found.values()):
        raise ValueError("The current manuscript requires exactly one source for each chapter 1–28")

    chapters = []
    for number in range(1, 29):
        path = found[number][0]
        raw = path.read_text(encoding="utf-8").strip()
        headings = list(TITLE_RE.finditer(raw))
        if len(headings) != 1 or int(headings[0].group(1)) != number:
            raise ValueError(f"{path.name}: expected one matching chapter heading")
        prefix = raw[:headings[0].start()].strip()
        expected_prefix = f"# {ACTS[number]}" if number in ACTS else ""
        if prefix != expected_prefix:
            raise ValueError(f"{path.name}: unexpected or missing act heading")
        body = raw[headings[0].end():].strip()
        if not body or any(mark in body for mark in ("**", "`", "[[PAGE_BREAK]]")):
            raise ValueError(f"{path.name}: empty body or unsupported markup")
        if 2 * len(ITALIC_RE.findall(body)) != body.count("*"):
            raise ValueError(f"{path.name}: unmatched or unsupported emphasis")
        blocks = [re.sub(r"\s*\n\s*", " ", part.strip())
                  for part in re.split(r"\n\s*\n", body) if part.strip()]
        if any(part.startswith("#") or ("---" in part and part != "---") for part in blocks):
            raise ValueError(f"{path.name}: unexpected heading or scene break")
        chapters.append({"number": number, "title": headings[0].group(2),
                         "raw": raw, "blocks": blocks})
    return chapters


def load_epilogue(source: Path = SOURCE) -> dict:
    path = source / "epilogue.md"
    raw = path.read_text(encoding="utf-8").strip()
    if not raw.startswith("# Epilogue\n\n"):
        raise ValueError("epilogue.md: expected Epilogue heading")
    body = raw[len("# Epilogue\n\n"):]
    blocks = [re.sub(r"\s*\n\s*", " ", part.strip())
              for part in re.split(r"\n\s*\n", body) if part.strip()]
    if (blocks.count("---") != 2 or any(b.startswith("#") or ("---" in b and b != "---") for b in blocks)
            or "**" in body or "`" in body or "[[PAGE_BREAK]]" in body
            or 2 * len(ITALIC_RE.findall(body)) != body.count("*")):
        raise ValueError("epilogue.md: expected three documents and supported markup")
    return {"raw": raw, "blocks": blocks}


def render_markdown(chapters: list[dict]) -> str:
    out = ["# REVENUE — Working Manuscript", "", f"**{STATUS}**", "", "## Contents", ""]
    for chapter in chapters:
        n = chapter["number"]
        if n in ACTS:
            out.extend([f"**{ACTS[n]}**", ""])
        out.append(f"- [Chapter {n}: {chapter['title']}](#chapter-{n})")
    out.extend(["- [Epilogue](#epilogue)", ""])
    for chapter in chapters:
        out.extend([f'<a id="chapter-{chapter["number"]}"></a>', "", chapter["raw"], ""])
    out.extend(['<a id="epilogue"></a>', "", load_epilogue()["raw"], ""])
    return "\n".join(out).rstrip() + "\n"


def inline_html(text: str) -> str:
    escaped = html.escape(text, quote=False)
    return ITALIC_RE.sub(lambda match: f"<em>{match.group(1)}</em>", escaped)


def render_html(chapters: list[dict]) -> str:
    out = ["<!doctype html>", '<html lang="en">', "<head>", '<meta charset="utf-8">',
           '<meta name="viewport" content="width=device-width, initial-scale=1">',
           "<title>REVENUE — Chapters 1–28 — Working Manuscript</title>", "<style>",
           "body { font-family: Georgia; color: #24211e; background: #f5f3ed; margin: 0; }",
           "main { max-width: 42rem; margin: 0 auto; padding: 3rem 1.5rem 5rem; background: white; }",
           "h1, h2 { line-height: 1.2; text-align: center; }",
           ".status { color: #59534d; font-size: .9rem; line-height: 1.5; }",
           "nav { border-top: 1px solid #d9d3c8; border-bottom: 1px solid #d9d3c8; margin: 2rem 0; padding: 1rem 0; }",
           "nav h2, nav h3 { text-align: left; font-size: 1.05rem; }",
           "nav ol { padding-left: 2rem; line-height: 1.65; }",
           "a { color: #463d35; }",
           ".act-title { margin: 4rem 0 2rem; font-size: 1.55rem; }",
           "section.chapter { margin: 3.5rem 0 0; }",
           "section.chapter h2 { font-size: 1.35rem; margin: 0 0 2rem; }",
           "section.chapter p { font-size: 1.08rem; line-height: 1.7; margin: 0 0 1rem; }",
           "section.chapter p.scene-break { text-align: center; letter-spacing: .55em; margin: 2rem 0; }",
           "@media print { body { background: white; } main { max-width: none; padding: 0; } "
           "section.chapter { break-before: page; } nav a { color: inherit; text-decoration: none; } }",
           "</style>", "</head>", "<body>", "<main>", "<h1>REVENUE</h1>",
           f'<p class="status">{html.escape(STATUS)}</p>',
           '<nav aria-label="Contents"><h2>Contents</h2>']
    for chapter in chapters:
        n = chapter["number"]
        if n in ACTS:
            if n != 1:
                out.append("</ol>")
            out.append(f'<h3>{html.escape(ACTS[n])}</h3><ol start="{n}">')
        out.append(f'<li><a href="#chapter-{n}">{html.escape(chapter["title"])}</a></li>')
    out.extend(["</ol>", '<p><a href="#epilogue">Epilogue</a></p>', "</nav>"])
    for chapter in chapters:
        n = chapter["number"]
        if n in ACTS:
            out.append(f'<h1 class="act-title">{html.escape(ACTS[n])}</h1>')
        out.append(f'<section class="chapter" id="chapter-{n}" data-chapter="{n}">')
        out.append(f'<h2>Chapter {n}: {html.escape(chapter["title"])}</h2>')
        for block in chapter["blocks"]:
            if block == "---":
                out.append('<p class="scene-break" role="separator" aria-label="Scene break">* * *</p>')
            else:
                out.append(f"<p>{inline_html(block)}</p>")
        out.append("</section>")
    out.extend(['<section class="chapter" id="epilogue">', '<h2>Epilogue</h2>'])
    for block in load_epilogue()["blocks"]:
        if block == "---":
            out.append('<p class="scene-break" role="separator" aria-label="Document break">* * *</p>')
        else:
            out.append(f"<p>{inline_html(block)}</p>")
    out.extend(["</section>", "</main>", "</body>", "</html>"])
    return "\n".join(out) + "\n"


def products(source: Path = SOURCE) -> dict[str, str]:
    chapters = load_chapters(source)
    return {"REVENUE-full-manuscript.md": render_markdown(chapters),
            "REVENUE-full-manuscript.html": render_html(chapters)}


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="verify existing outputs without writing")
    args = parser.parse_args(argv)
    try:
        rendered = products()
    except (OSError, ValueError) as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 1
    if args.check:
        stale = [name for name, text in rendered.items()
                 if not (OUTPUT / name).is_file() or (OUTPUT / name).read_text(encoding="utf-8") != text]
        if stale:
            print("FAIL — missing or stale: " + ", ".join(stale), file=sys.stderr)
            return 1
        print("PASS — Chapters 1–28 match both local reading copies; no files written.")
    else:
        OUTPUT.mkdir(parents=True, exist_ok=True)
        for name, text in rendered.items():
            path = OUTPUT / name
            path.write_text(text, encoding="utf-8")
            print(f"Wrote {path.relative_to(ROOT)} ({len(text.encode('utf-8')):,} bytes)")
        print("Working snapshot only. No existing Drive document or audiobook script was changed.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
