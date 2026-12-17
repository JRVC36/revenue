#!/usr/bin/env python3
"""Build a browser-friendly and editable Act Three review copy from Chapters 18–28.

This is a local, deterministic reading build. It does not publish to Drive or create
an audiobook script. The numbered chapter files remain the editable source.

    python3 tools/build_act_three.py           # rebuild both files
    python3 tools/build_act_three.py --check   # compare existing files without writing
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
ACT_HEADING = "# Act Three: The Reckoning"
TITLE_RE = re.compile(r"^## Chapter (\d+): (.+)$", re.MULTILINE)
ITALIC_RE = re.compile(r"(?<!\*)\*([^*\n]+)\*(?!\*)")


def load_chapters(source: Path = SOURCE) -> list[dict]:
    """Fail closed on gaps, duplicate numbers, bad headings or unsupported markup."""
    found: dict[int, list[Path]] = {}
    for path in sorted(source.glob("[0-9][0-9]-*.md")):
        n = int(path.name[:2])
        if 18 <= n <= 28:
            found.setdefault(n, []).append(path)
    expected = set(range(18, 29))
    if set(found) != expected or any(len(paths) != 1 for paths in found.values()):
        raise ValueError("Act Three requires exactly one numbered source for each chapter 18–28")

    chapters = []
    for number in sorted(found):
        path = found[number][0]
        raw = path.read_text(encoding="utf-8").strip()
        headings = list(TITLE_RE.finditer(raw))
        if len(headings) != 1 or int(headings[0].group(1)) != number:
            raise ValueError(f"{path.name}: expected one matching chapter heading")
        prefix = raw[:headings[0].start()].strip()
        if prefix != (ACT_HEADING if number == 18 else ""):
            raise ValueError(f"{path.name}: unexpected text before chapter heading")
        body = raw[headings[0].end():].strip()
        if not body:
            raise ValueError(f"{path.name}: empty chapter")
        if "**" in body or "`" in body or "[[PAGE_BREAK]]" in body:
            raise ValueError(f"{path.name}: unsupported inline markup or page marker")
        if len(ITALIC_RE.findall(body)) * 2 != body.count("*"):
            raise ValueError(f"{path.name}: unmatched or unsupported emphasis")
        blocks = [re.sub(r"\s*\n\s*", " ", part.strip())
                  for part in re.split(r"\n\s*\n", body) if part.strip()]
        if any(block.startswith("#") or ("---" in block and block != "---") for block in blocks):
            raise ValueError(f"{path.name}: unexpected heading or scene break")
        chapters.append({"number": number, "title": headings[0].group(2),
                         "raw": raw, "body": body, "blocks": blocks})
    return chapters


def render_markdown(chapters: list[dict]) -> str:
    lines = ["# REVENUE — Act Three", "",
             "**Revised local working draft for author review.** Chapters 18–28; the separate documentary "
             "epilogue is not included. Drive snapshots do not include this local revision.", "", "## Contents", ""]
    for ch in chapters:
        lines.append(f"- [Chapter {ch['number']}: {ch['title']}](#chapter-{ch['number']})")
    lines.append("")
    for ch in chapters:
        lines.extend([f'<a id="chapter-{ch["number"]}"></a>', "", ch["raw"], ""])
    return "\n".join(lines).rstrip() + "\n"


def inline_html(text: str) -> str:
    escaped = html.escape(text, quote=False)
    return ITALIC_RE.sub(lambda match: f"<em>{match.group(1)}</em>", escaped)


def render_html(chapters: list[dict]) -> str:
    out = ["<!doctype html>", '<html lang="en">', "<head>",
           '<meta charset="utf-8">', '<meta name="viewport" content="width=device-width, initial-scale=1">',
           "<title>REVENUE — Act Three</title>", "<style>",
           "body { color: #24211e; background: #f5f3ed; margin: 0; font-family: Georgia, serif; }",
           "main { max-width: 42rem; margin: 0 auto; padding: 3rem 1.5rem 5rem; background: #fff; }",
           "h1, h2 { line-height: 1.2; text-wrap: balance; }",
           "h1 { text-align: center; margin: 1rem 0; }",
           ".status { text-align: center; color: #59534d; font-size: .9rem; line-height: 1.5; }",
           "nav { border-top: 1px solid #d9d3c8; border-bottom: 1px solid #d9d3c8; "
           "margin: 2.5rem 0; padding: 1rem 0; }",
           "nav h2 { font-size: 1.05rem; margin: 0 0 .7rem; }",
           "nav ol { margin: 0; padding-left: 2rem; line-height: 1.75; }",
           "a { color: #463d35; text-decoration-color: #a49a8c; }",
           "section.chapter { margin: 4rem 0 0; }",
           "section.chapter h2 { text-align: center; font-size: 1.35rem; margin: 0 0 2rem; }",
           "section.chapter p { font-size: 1.08rem; line-height: 1.7; margin: 0 0 1rem; }",
           ".scene-break { text-align: center; letter-spacing: .55em; margin: 2rem 0; }",
           "@media print { body { background: white; } main { max-width: none; padding: 0; } "
           "section.chapter { break-before: page; } nav a { color: inherit; text-decoration: none; } }",
           "</style>", "</head>", "<body>", "<main>",
           "<h1>REVENUE<br>Act Three: The Reckoning</h1>",
           '<p class="status">Revised local working draft for author review · Chapters 18–28<br>'
           'The separate documentary epilogue is not included. Drive snapshots do not include this local revision.</p>',
           '<nav aria-label="Contents"><h2>Contents</h2><ol start="18">']
    for ch in chapters:
        out.append(f'<li><a href="#chapter-{ch["number"]}">{html.escape(ch["title"])}</a></li>')
    out.append("</ol></nav>")
    for ch in chapters:
        n = ch["number"]
        out.append(f'<section class="chapter" id="chapter-{n}" data-chapter="{n}">')
        out.append(f'<h2>Chapter {n}: {html.escape(ch["title"])}</h2>')
        for block in ch["blocks"]:
            if block == "---":
                out.append('<div class="scene-break" role="separator" aria-label="Scene break">* * *</div>')
            else:
                out.append(f"<p>{inline_html(block)}</p>")
        out.append("</section>")
    out.extend(["</main>", "</body>", "</html>"])
    return "\n".join(out) + "\n"


def products(source: Path = SOURCE) -> dict[str, str]:
    chapters = load_chapters(source)
    return {"REVENUE-act-three.md": render_markdown(chapters),
            "REVENUE-act-three.html": render_html(chapters)}


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="verify existing files without writing")
    args = parser.parse_args(argv)
    try:
        rendered = products()
    except (OSError, ValueError) as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 1
    if args.check:
        failures = []
        for name, expected in rendered.items():
            path = OUTPUT / name
            if not path.is_file() or path.read_text(encoding="utf-8") != expected:
                failures.append(name)
        if failures:
            print("FAIL — missing or stale: " + ", ".join(failures), file=sys.stderr)
            return 1
        print("PASS — Chapters 18–28 match both local reading copies; no files written.")
    else:
        OUTPUT.mkdir(parents=True, exist_ok=True)
        for name, text in rendered.items():
            path = OUTPUT / name
            path.write_text(text, encoding="utf-8")
            print(f"Wrote {path.relative_to(ROOT)} ({len(text.encode('utf-8')):,} bytes)")
        print("Working draft only. No Drive file or audiobook script was created or replaced.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
