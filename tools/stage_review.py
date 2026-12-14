#!/usr/bin/env python3
"""Label the current 12-chapter build for author review without changing legacy mirrors.

Run tools/compile.py first. The HTML intentionally retains the compiler's [[PAGE_BREAK]]
markers: after conversion to a Google Doc, replace them with real page breaks from the
end of the document toward the beginning. The TTS file is text, not generated audio.
"""
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "tools"))
import compile as book_compile  # noqa: E402


HTML_NOTICE = (
    '<p style="text-align:center"><b>AUTHOR REVIEW COPY — Chapters 1–12. '
    'Chapters 9–12 are drafts awaiting author review; the novel is unfinished.</b></p>'
)
ACT_NOTICE = (
    '<p style="text-align:center"><b>Chapters 9–12: drafts awaiting author review. '
    'Historical and legal research remains open.</b></p>'
)
TTS_NOTICE = (
    "Author review copy. Chapters one through twelve. Chapters nine through twelve "
    "are drafts awaiting author review. The novel is unfinished.\n\n"
)


def label_html(source: str) -> str:
    title_page = "  <p>Kevin Russell</p>\n</div>"
    act_two = "<h1>Act II: The Weight of It</h1>"
    if source.count(title_page) != 1 or source.count(act_two) != 1:
        raise ValueError("Unexpected compiled HTML layout; review status was not added")
    return source.replace(title_page, title_page + "\n" + HTML_NOTICE, 1).replace(
        act_two, act_two + "\n" + ACT_NOTICE, 1
    )


def label_tts(source: str) -> str:
    act_two = "Act Two. The Weight of It.\n\n"
    if source.count(act_two) != 1:
        raise ValueError("Unexpected TTS layout; review status was not added")
    return TTS_NOTICE + source.replace(
        act_two,
        act_two + "The following chapters are drafts awaiting author review.\n\n",
        1,
    )


def main() -> int:
    chapters = book_compile.load_chapters()
    numbers = [int(ch["path"].name[:2]) for ch in chapters]
    if numbers != list(range(1, 13)):
        raise SystemExit("Expected exactly Chapters 1–12; revise the review label before staging.")
    html = ROOT / "dist" / "revenue.html"
    tts = ROOT / "dist" / "revenue-audiobook.txt"
    if not html.is_file() or not tts.is_file():
        raise SystemExit("Run python3 tools/compile.py before staging the review build.")
    oldest_output = min(html.stat().st_mtime_ns, tts.stat().st_mtime_ns)
    inputs = [ch["path"] for ch in chapters] + [ROOT / "tools" / "compile.py"]
    if any(path.stat().st_mtime_ns > oldest_output for path in inputs):
        raise SystemExit("Compiled output is older than its source; run tools/compile.py again.")
    output = ROOT / "dist" / "drive"
    output.mkdir(parents=True, exist_ok=True)
    review_html = output / "revenue-review-chapters-01-12.html"
    review_tts = output / "revenue-review-chapters-01-12-tts.txt"
    review_html.write_text(label_html(html.read_text(encoding="utf-8")), encoding="utf-8")
    review_tts.write_text(label_tts(tts.read_text(encoding="utf-8")), encoding="utf-8")
    print(f"staged review compilation → {review_html.relative_to(ROOT)}")
    print(f"staged review TTS text    → {review_tts.relative_to(ROOT)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
