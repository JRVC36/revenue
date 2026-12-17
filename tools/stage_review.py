#!/usr/bin/env python3
"""Stage explicitly scoped working copies without touching Drive.

The default compilation is Chapters 1–12 even if later chapters exist. Use
``--through 13`` or ``--through 17`` for separately named and correctly labeled
1–13 or 1–17 builds. Chapters beyond the author's primarily approved range are
marked as awaiting author review. Qualified approval refers to prior versions,
not automatic approval of later revisions. Each build uses its selected sources,
never the all-chapter dist/revenue.* outputs. If Chapter 13 exists, its separate working-copy
HTML is also staged; a wider build additionally stages each later chapter through N
with its individual review status.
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
# The author's qualified review designation is recorded in canon/canon-v1.md.
# Extend this range only when the author reviews additional chapters.
FIRST_REVIEWED = 9
LAST_PRIMARILY_APPROVED = 13
SEPARATE_CHAPTER = 13


def chapter_span(first: int, last: int, spoken: bool = False) -> str:
    if first == last:
        number = book_compile.number_words(first) if spoken else str(first)
        return f"Chapter {number}"
    if spoken:
        return f"Chapters {book_compile.number_words(first)} through {book_compile.number_words(last)}"
    return f"Chapters {first}–{last}"


def primary_statement(through: int, spoken: bool = False) -> str:
    last = min(through, LAST_PRIMARILY_APPROVED)
    span = chapter_span(FIRST_REVIEWED, last, spoken)
    return (f"Prior versions of {span.lower()} were reviewed and primarily approved by the author; "
            "any subsequent changes await review")


def pending_statement(through: int, spoken: bool = False) -> str:
    if through <= LAST_PRIMARILY_APPROVED:
        return ""
    first = LAST_PRIMARILY_APPROVED + 1
    span = chapter_span(first, through, spoken)
    verb = "awaits" if first == through else "await"
    return f"{span} {verb} author review"


def label_html(source: str, through: int = 12) -> str:
    title_page = f"  <p>{AUTHOR}</p>\n</div>"
    act_two = "<h1>Act II: The Weight of It</h1>"
    if source.count(title_page) != 1 or source.count(act_two) != 1:
        raise ValueError("Unexpected compiled HTML layout; review status was not added")
    primary = primary_statement(through)
    pending = pending_statement(through)
    if pending:
        status = f"{primary}; {pending}. Historical and legal research remains open."
    else:
        status = f"{primary}; historical and legal research remains open."
    title_notice = (
        f'<p style="text-align:center"><b>WORKING COPY — Chapters 1–{through}. '
        f'{status} The novel is unfinished.</b></p>'
    )
    pending_note = f" {pending}." if pending else ""
    act_notice = (
        f'<p style="text-align:center"><b>{primary}.{pending_note} '
        f'Historical and legal research remains open.</b></p>'
    )
    return source.replace(title_page, title_page + "\n" + title_notice, 1).replace(
        act_two, act_two + "\n" + act_notice, 1
    )


def label_tts(source: str, through: int = 12) -> str:
    act_two = "Act Two. The Weight of It.\n\n"
    if source.count(act_two) != 1:
        raise ValueError("Unexpected TTS layout; review status was not added")
    last = book_compile.number_words(through)
    primary = primary_statement(through, spoken=True)
    pending = pending_statement(through, spoken=True)
    pending_note = f" {pending}." if pending else ""
    status = f"{primary}.{pending_note} Historical and legal research remains open."
    notice = (f"Working copy. Chapters one through {last}. {status} The novel is unfinished. "
              "This text to speech script has known conversion defects and is not production ready.\n\n")
    return notice + source.replace(act_two, act_two + status + "\n\n", 1)


def select_chapters(chapters: list[dict], through: int) -> list[dict]:
    """Select exactly 1..through; fail closed on gaps or duplicate numbers."""
    if not FIRST_REVIEWED <= through <= 99:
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
    if FIRST_REVIEWED <= number <= LAST_PRIMARILY_APPROVED:
        status = (f"A prior version of Chapter {number} was reviewed and primarily approved by the author; "
                  "any subsequent changes await review.")
    elif number > LAST_PRIMARILY_APPROVED:
        status = f"Chapter {number} awaits author review."
    else:
        status = f"Chapter {number}."
    banner = (
        f'<p style="text-align:center"><b>WORKING COPY — {status} '
        'Historical research remains open.</b></p>'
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
        separate_numbers = range(SEPARATE_CHAPTER, max(SEPARATE_CHAPTER, args.through) + 1)
        standalones = [(number, render_separate_chapter(chapters, number))
                       for number in separate_numbers]
    except ValueError as exc:
        raise SystemExit(str(exc)) from exc

    output = ROOT / "dist" / "drive"
    output.mkdir(parents=True, exist_ok=True)
    stem = f"revenue-review-chapters-01-{args.through:02d}"
    review_html = output / f"{stem}.html"
    review_tts = output / f"{stem}-tts.txt"
    review_html.write_text(html, encoding="utf-8")
    review_tts.write_text(tts, encoding="utf-8")
    print(f"staged working compilation → {review_html.relative_to(ROOT)}")
    print(f"staged TTS text           → {review_tts.relative_to(ROOT)}")
    for number, standalone in standalones:
        if standalone is not None:
            chapter_html = output / f"chapter-{number:02d}-author-review.html"
            chapter_html.write_text(standalone, encoding="utf-8")
            print(f"staged separate chapter   → {chapter_html.relative_to(ROOT)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
