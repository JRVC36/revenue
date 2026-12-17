#!/usr/bin/env python3
"""Compare exports of the combined 1–28 Google Doc with the chapter sources.

Export the current Google Doc to DOCX and, optionally, plain text, then run:

    python3 tools/verify_google_doc_export.py path/to/export.docx --text path/to/export.txt
    python3 tools/verify_google_doc_export.py path/to/export.docx --source snapshots/pre-editorial-revisions/manuscript

The optional source directory lets an older export be compared with its preserved
baseline instead of today's working files. The check covers all main-story act headings, chapter headings, paragraph text,
scene-break positions and character-level italics. It checks Georgia in the
DOCX font declarations. The cover/contents, visual pagination, comments,
suggestions and edits made after export are not verified. No files are changed.
"""
from __future__ import annotations

import argparse
import re
import sys
import xml.etree.ElementTree as ET
from pathlib import Path
from zipfile import BadZipFile, ZipFile

import build_full_manuscript as source

W = "{http://schemas.openxmlformats.org/wordprocessingml/2006/main}"
MATH = "{http://schemas.openxmlformats.org/officeDocument/2006/math}"


def source_block(raw: str) -> tuple[str, tuple[bool, ...]]:
    if raw == "---":
        return "* * *", (False,) * 5
    pieces: list[str] = []
    mask: list[bool] = []
    cursor = 0
    for match in source.ITALIC_RE.finditer(raw):
        normal, italic = raw[cursor:match.start()], match.group(1)
        pieces.extend((normal, italic))
        mask.extend([False] * len(normal))
        mask.extend([True] * len(italic))
        cursor = match.end()
    tail = raw[cursor:]
    pieces.append(tail)
    mask.extend([False] * len(tail))
    return "".join(pieces), tuple(mask)


def source_paragraphs(source_dir: Path | None = None) -> list[tuple[str, tuple[bool, ...]]]:
    paragraphs = []
    for chapter in source.load_chapters(source_dir or source.SOURCE):
        number = chapter["number"]
        if number in source.ACTS:
            title = source.ACTS[number]
            paragraphs.append((title, (False,) * len(title)))
        title = f"Chapter {number}: {chapter['title']}"
        paragraphs.append((title, (False,) * len(title)))
        paragraphs.extend(source_block(block) for block in chapter["blocks"])
    return paragraphs


def enabled(element: ET.Element | None, default: bool = False) -> bool:
    if element is None:
        return default
    return element.get(W + "val", "1").lower() not in {"0", "false", "off"}


def docx_paragraphs(path: Path) -> list[tuple[str, tuple[bool, ...]]]:
    with ZipFile(path) as archive:
        document = ET.fromstring(archive.read("word/document.xml"))
        styles = ET.fromstring(archive.read("word/styles.xml"))
    body = document.find(W + "body")
    if body is None or any(child.tag not in {W + "p", W + "sectPr"} for child in body):
        raise ValueError("Unsupported document body: expected paragraphs, not tables or embedded objects")

    defaults = styles.find(f"./{W}docDefaults/{W}rPrDefault/{W}rPr")
    default_italic = enabled(defaults.find(W + "i") if defaults is not None else None)
    font = defaults.find(W + "rFonts") if defaults is not None else None
    if font is None or any(font.get(W + key) != "Georgia" for key in ("ascii", "hAnsi", "eastAsia", "cs")):
        raise ValueError("The DOCX default font is not Georgia")
    for font in list(styles.iter(W + "rFonts")) + list(document.iter(W + "rFonts")):
        if any(key.endswith("Theme") or (key in {W + x for x in ("ascii", "hAnsi", "eastAsia", "cs")} and value != "Georgia")
               for key, value in font.attrib.items()):
            raise ValueError("A DOCX font declaration is not Georgia")

    style_map = {style.get(W + "styleId"): style for style in styles.findall(W + "style")}
    default_style = next((style.get(W + "styleId") for style in styles.findall(W + "style")
                          if style.get(W + "type") == "paragraph"
                          and style.get(W + "default", "0").lower() in {"1", "true", "on"}), "Normal")

    def inherited_italic(style_id: str, seen: set[str] | None = None) -> bool:
        seen = set() if seen is None else seen
        if style_id in seen or style_id not in style_map:
            raise ValueError(f"Unknown or cyclic DOCX paragraph style: {style_id}")
        seen.add(style_id)
        style = style_map[style_id]
        rpr = style.find(W + "rPr")
        prop = rpr.find(W + "i") if rpr is not None else None
        if prop is not None:
            return enabled(prop)
        based = style.find(W + "basedOn")
        return inherited_italic(based.get(W + "val"), seen) if based is not None else default_italic

    result = []
    for paragraph in body.findall(W + "p"):
        if any(element.tag.startswith(MATH) for element in paragraph.iter()):
            raise ValueError("Unsupported DOCX equation; text may have been converted during import")
        ppr = paragraph.find(W + "pPr")
        style = ppr.find(W + "pStyle") if ppr is not None else None
        base_italic = inherited_italic(style.get(W + "val") if style is not None else default_style)
        chunks: list[str] = []
        mask: list[bool] = []
        for run in paragraph.iter(W + "r"):
            if any(child.tag not in {W + "rPr", W + "t"} for child in run):
                raise ValueError("Unsupported DOCX run content (such as a tab, equation, field, or image)")
            rpr = run.find(W + "rPr")
            if rpr is not None and rpr.find(W + "rStyle") is not None:
                raise ValueError("Unsupported DOCX character-style inheritance")
            prop = rpr.find(W + "i") if rpr is not None else None
            italic = enabled(prop, base_italic)
            text = "".join(item.text or "" for item in run.findall(W + "t"))
            chunks.append(text)
            mask.extend([italic] * len(text))
        result.append(("".join(chunks), tuple(mask)))
    return result


def chapter_section(paragraphs: list[tuple[str, tuple[bool, ...]]],
                    source_dir: Path | None = None) -> list[tuple[str, tuple[bool, ...]]]:
    first = "Chapter 1: " + source.load_chapters(source_dir or source.SOURCE)[0]["title"]
    matches = [index for index, (text, _) in enumerate(paragraphs) if text == first]
    if len(matches) != 1 or matches[0] == 0:
        raise ValueError("Could not uniquely locate the first chapter in the export")
    return paragraphs[matches[0] - 1:]


def compare(expected: list, actual: list, label: str) -> None:
    if len(expected) != len(actual):
        raise ValueError(f"{label}: expected {len(expected)} paragraphs/lines, found {len(actual)}")
    for index, (left, right) in enumerate(zip(expected, actual), 1):
        if left != right:
            raise ValueError(f"{label}: text, paragraph boundary, or emphasis differs at body paragraph {index}")


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("docx", type=Path, help="DOCX exported from the combined Google Doc")
    parser.add_argument("--text", type=Path, help="optional plain-text export of the same revision")
    parser.add_argument("--source", type=Path, default=source.SOURCE,
                        help="chapter directory to compare (default: current manuscript/)")
    args = parser.parse_args(argv)
    try:
        expected = source_paragraphs(args.source)
        compare(expected, chapter_section(docx_paragraphs(args.docx), args.source), "DOCX")
        if args.text:
            lines = args.text.read_text(encoding="utf-8-sig").splitlines()
            plain = [(line, ()) for line in lines]
            visible = [text for text, _ in chapter_section(plain, args.source)]
            compare([text for text, _ in expected], visible, "plain text")
    except (OSError, ValueError, BadZipFile, KeyError, ET.ParseError) as exc:
        print(f"FAIL — {exc}", file=sys.stderr)
        return 1
    breaks = sum(text == "* * *" for text, _ in expected)
    spans = sum(len(source.ITALIC_RE.findall(block)) for c in source.load_chapters(args.source)
                for block in c["blocks"] if block != "---")
    print(f"PASS — 28 chapters: {len(expected):,} body/heading paragraphs, {breaks} scene breaks, "
          f"{spans} italic spans and Georgia DOCX font declarations match {args.source}.")
    if args.text:
        print("PASS — plain-text export has the same ordered text and paragraph boundaries.")
    print("Cover/contents, visual layout, comments, suggestions and subsequent edits are not verified.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
