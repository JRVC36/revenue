#!/usr/bin/env python3
"""Stage explicitly scoped, unapproved author-review builds without touching Drive.

The default compilation is Chapters 1–12 even if later chapters exist. Use
``--through 13`` for a separately named and correctly labeled 1–13 build. Both are
built directly from the selected sources, never from the all-chapter dist/revenue.*
outputs. If Chapter 13 exists, its separately labeled review HTML is also staged.
The TTS file is text, not generated audio. [[PAGE_BREAK]] markers in compilations
must still be turned into real page breaks after a Google Docs import.
"""
from __future__ import annotations

import argparse
import copy
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "tools"))
import compile as book_compile  # noqa: E402
import drive_stage  # noqa: E402

TITLE = "REVENUE"
AUTHOR = "Kevin Russell"
FIRST_DRAFT = 9
SEPARATE_REVIEW_CHAPTER = 13


def label_html(source: str, through: int = 12) -> str:
    title_page = f"  <p>{AUTHOR}</p>\n</div>"
    act_two = "<h1>Act II: The Weight of It</h1>"
    if source.count(title_page) != 1 or source.count(act_two) != 1:
        raise ValueError("Unexpected compiled HTML layout; review status was not added")
    title_notice = (
        f'<p style="text-align:center"><b>AUTHOR REVIEW COPY — Chapters 1–{through}. '
        f'Chapters {FIRST_DRAFT}–{through} are drafts awaiting author review; '
        'the novel is unfinished.</b></p>'
    )
    act_notice = (
        f'<p style="text-align:center"><b>Chapters {FIRST_DRAFT}–{through}: '
        'drafts awaiting author review. Historical and legal research remains open.</b></p>'
    )
    return source.replace(title_page, title_page + "\n" + title_notice, 1).replace(
        act_two, act_two + "\n" + act_notice, 1
    )


def label_tts(source: str, through: int = 12) -> str:
    act_two = "Act Two. The Weight of It.\n\n"
    if source.count(act_two) != 1:
        raise ValueError("Unexpected TTS layout; review status was not added")
    last = book_compile.number_words(through)
    first = book_compile.number_words(FIRST_DRAFT)
    notice = (
        f"Author review copy. Chapters one through {last}. Chapters {first} through "
        f"{last} are drafts awaiting author review. The novel is unfinished.\n\n"
    )
    return notice + source.replace(
        act_two,
        act_two + "The following chapters are drafts awaiting author review.\n\n",
        1,
    )


def select_chapters(chapters: list[dict], through: int) -> list[dict]:
    """Select exactly 1..through; fail closed on gaps or duplicate numbers."""
    if not FIRST_DRAFT <= through <= 99:
        raise ValueError("Review range must end between chapters 9 and 99")
    if any(ch["num"] < 1 for ch in chapters):
        raise ValueError("Chapter numbers must be positive")
    chosen = [ch for ch in chapters if ch["num"] <= through]
    if [ch["num"] for ch in chosen] != list(range(1, through + 1)):
        raise ValueError(f"Expected one ordered copy of every chapter 1–{through}")
    return chosen


def render_review(chapters: list[dict], through: int) -> tuple[str, str]:
    # split_acts removes headings from its inputs, so do not mutate the caller's chapters.
    selected = copy.deepcopy(select_chapters(chapters, through))
    acts = book_compile.split_acts(selected)
    return (
        label_html(book_compile.build_html(TITLE, AUTHOR, acts), through),
        label_tts(book_compile.build_audiobook(TITLE, AUTHOR, acts), through),
    )


def render_separate_chapter(chapters: list[dict], number: int) -> str | None:
    matches = [ch for ch in chapters if ch["num"] == number]
    if not matches:
        return None
    if len(matches) != 1:
        raise ValueError(f"Expected at most one Chapter {number}")
    source = drive_stage.build_chapter_html(matches[0])
    if source.count("<body>") != 1:
        raise ValueError("Unexpected chapter HTML layout; review status was not added")
    banner = (
        f'<p style="text-align:center"><b>AUTHOR REVIEW COPY — Chapter {number} '
        'is an unapproved draft. Historical research remains open.</b></p>'
    )
    return source.replace("<body>", "<body>\n" + banner, 1)


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--through", type=int, default=12, metavar="N",
                        help="last chapter for this separately labeled build (default: 12)")
    args = parser.parse_args(argv)
    chapters = book_compile.load_chapters()
    try:
        html, tts = render_review(chapters, args.through)
        standalone = render_separate_chapter(chapters, SEPARATE_REVIEW_CHAPTER)
    except ValueError as exc:
        raise SystemExit(str(exc)) from exc

    output = ROOT / "dist" / "drive"
    output.mkdir(parents=True, exist_ok=True)
    stem = f"revenue-review-chapters-01-{args.through:02d}"
    review_html = output / f"{stem}.html"
    review_tts = output / f"{stem}-tts.txt"
    review_html.write_text(html, encoding="utf-8")
    review_tts.write_text(tts, encoding="utf-8")
    print(f"staged review compilation → {review_html.relative_to(ROOT)}")
    print(f"staged review TTS text    → {review_tts.relative_to(ROOT)}")
    if standalone is not None:
        chapter_html = output / f"chapter-{SEPARATE_REVIEW_CHAPTER:02d}-author-review.html"
        chapter_html.write_text(standalone, encoding="utf-8")
        print(f"staged separate review    → {chapter_html.relative_to(ROOT)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
