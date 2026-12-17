#!/usr/bin/env python3
"""Rebuild or validate the separate REVENUE editorial proposal.

The default is read-only verification. Pass --build to regenerate only the
review's change log and compiled outputs; canonical manuscript, project tools,
and Drive documents are never written. Python 3.9+; standard library only.
"""
from __future__ import annotations

import argparse
import copy
import hashlib
import importlib.util
import json
import re
import sys
from collections import Counter
from html.parser import HTMLParser
from pathlib import Path

REVIEW = Path(__file__).resolve().parent
ROOT = REVIEW.parent
SOURCE = ROOT / "manuscript"
PROPOSED = REVIEW / "revised-chapters"
COMPILED = REVIEW / "compiled"
TITLE = "REVENUE — Proposed Revision, Chapters 1–17"
AUTHOR = "Kevin Russell"
STATUS = "Separate editorial proposal · Chapters 1–17<br>Unfinished novel · All edits await author approval"
TTS_STATUS = "This is a separate editorial proposal of an unfinished manuscript. All changes await author approval."


def check(condition: bool, message: str) -> None:
    if not condition:
        raise ValueError(message)


def chapter_paths(directory: Path) -> list[Path]:
    return sorted(directory.glob("[0-9][0-9]-*.md"))


def read_records() -> tuple[list[dict], list[Path]]:
    # This is a frozen 1–17 review, even when later manuscript chapters exist.
    files = [p for p in chapter_paths(SOURCE) if int(p.name[:2]) <= 17]
    proposed = chapter_paths(PROPOSED)
    names = [p.name for p in files]
    check(len(files) == 17, "Expected exactly 17 source chapters.")
    check([int(p.name[:2]) for p in files] == list(range(1, 18)), "Source chapters are not numbered 1–17.")
    check([p.name for p in proposed] == names, "Proposed chapter names/order differ from source.")

    hashes = json.loads((REVIEW / "source-sha256.json").read_text(encoding="utf-8"))
    check(set(hashes) == set(names), "The source hash manifest does not describe exactly these 17 chapters.")
    originals: dict[str, str] = {}
    for p in files:
        data = p.read_bytes()
        check(hashlib.sha256(data).hexdigest() == hashes[p.name], f"Source changed since proposal: {p.name}")
        originals[p.name] = data.decode("utf-8")

    edits = json.loads((REVIEW / "edits.json").read_text(encoding="utf-8"))
    check(len(edits) == 51, "Expected exactly 51 recorded edits.")
    check([e["id"] for e in edits] == [f"E{i:02d}" for i in range(1, 52)], "Edit IDs/order differ from E01–E51.")
    replay = originals.copy()
    for e in edits:
        name = e["file"]
        check(name in replay and e["chapter"] == int(name[:2]), f"{e['id']}: bad chapter/file.")
        check(e["before"] and e["before"] != e["after"], f"{e['id']}: empty or unchanged replacement.")
        check(e["lenses"] and all(x in "ABCDEFGHIJK" and len(x) == 1 for x in e["lenses"]),
              f"{e['id']}: invalid A–K lens.")
        check(replay[name].count(e["before"]) == 1, f"{e['id']}: source fragment is not unique during replay.")
        replay[name] = replay[name].replace(e["before"], e["after"], 1)
    for p in proposed:
        check(p.read_bytes() == replay[p.name].encode("utf-8"), f"Unlogged or missing edit: {p.name}")
    changed = {int(name[:2]) for name in names if originals[name] != replay[name]}
    check(changed == {1, 3, 4, 5, 6, 7, 8, 9, 11, 14, 16}, "Changed-chapter set differs from the report.")
    return edits, files


def change_log(edits: list[dict]) -> str:
    technical = {"E12", "E23", "E24", "E36", "E38", "E49"}
    pov = {"E30", "E35", "E50"}
    typography = {f"E{i:02d}" for i in range(43, 49)} | {"E51"}
    groups: list[tuple[str, list[dict]]] = [
        ("Legal, historical, and documentary claims", []),
        ("Physical staging, measurement, and technical plausibility", []),
        ("POV, repetition, and rhythm", []),
        ("Dialogue register and spoken honorifics", []),
    ]
    for e in edits:
        i = 1 if e["id"] in technical else 2 if e["id"] in pov else 3 if e["id"] in typography else 0
        groups[i][1].append(e)
    out = [
        "# REVENUE — proposed change log", "",
        "**Status:** Author-facing, reversible proposals only. Original `manuscript/` files and shared Drive documents were not replaced. The author allowed a full multi-beat proposal; no individual edit is yet accepted. Chapters 9–13 retain qualified primary approval; 14–17 await author review. The partial novel continues beyond Chapter 17.", "",
        "All 51 exact replacements below are drawn from `edits.json`. “Before” and “After” are the exact matched fragments, not necessarily whole paragraphs; surrounding words remain untouched by that entry. Original line numbers refer to the source files in `manuscript/`. Proposed and source line numbers may differ. A–K tags use the **new working taxonomy** defined in the six-phase report, not an inherited glossary.", "",
        "Unchanged in the proposal: Chapters 2, 10, 12, 13, 15, and 17. Recommendations for these remain in the report or research queue; unchanged does not mean verified.", "",
        "| Category | Edits |", "|---|---:|",
    ]
    for title, group in groups:
        out.append(f"| {title} | {len(group)} |")
    out.append("")
    for title, group in groups:
        out.extend([f"## {title}", ""])
        for e in group:
            original = (SOURCE / e["file"]).read_text(encoding="utf-8")
            check(original.count(e["before"]) == 1, f"{e['id']}: cannot identify an original line.")
            line = original.count("\n", 0, original.index(e["before"])) + 1
            out.extend([
                f"### {e['id']} · Chapter {e['chapter']} · source line {line}", "",
                f"**Lenses:** {', '.join(e['lenses'])}. **Reason:** {e['reason']}", "",
                "**Before — exact source fragment**", "", "```text", e["before"], "```", "",
                "**After — exact proposed fragment**", "", "```text", e["after"], "```", "",
            ])
    return "\n".join(out)


def compiler_module():
    path = ROOT / "tools" / "compile.py"
    spec = importlib.util.spec_from_file_location("revenue_review_compiler", path)
    check(spec is not None and spec.loader is not None, "Cannot load the project compiler.")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def independent_chapters() -> list[dict]:
    """Read chapter headings and bodies directly, without the shared compiler parser."""
    chapters = []
    for path in chapter_paths(PROPOSED):
        text = path.read_text(encoding="utf-8")
        headings = list(re.finditer(r"^## (Chapter (\d+):[^\n]*)$", text, re.M))
        acts = list(re.finditer(r"^# Act (One|Two): ([^\n]+)$", text, re.M))
        check(len(headings) == 1 and len(acts) <= 1, f"Unexpected headings in {path.name}.")
        number = int(headings[0][2])
        check(number == int(path.name[:2]), f"Chapter heading and filename disagree in {path.name}.")
        body = re.sub(r"^## Chapter \d+:[^\n]*\n?", "", text, count=1, flags=re.M)
        body = re.sub(r"^# Act (?:One|Two): [^\n]+\n?", "", body, count=1, flags=re.M).strip()
        chapters.append({"number": number, "title": headings[0][1], "body": body,
                         "act": (acts[0][1], acts[0][2]) if acts else None})
    check([c["number"] for c in chapters] == list(range(1, 18)), "Independent chapter order differs.")
    check([(c["number"], c["act"][0]) for c in chapters if c["act"]] == [(1, "One"), (9, "Two")],
          "Independent act boundaries differ.")
    return chapters


def markdown_paragraph(raw: str) -> tuple[str, tuple]:
    """Extract plain text and bold/italic character ranges from simple source Markdown."""
    raw = " ".join(raw.split())
    parts: list[str] = []
    spans = []
    cursor = 0
    length = 0
    for match in re.finditer(r"\*\*([^*]+)\*\*|\*([^*]+)\*", raw):
        prefix = raw[cursor:match.start()]
        check("*" not in prefix, "Unexpected unparsed Markdown emphasis.")
        parts.append(prefix)
        length += len(prefix)
        content = match[1] if match[1] is not None else match[2]
        style = "b" if match[1] is not None else "em"
        spans.append((style, length, length + len(content)))
        parts.append(content)
        length += len(content)
        cursor = match.end()
    suffix = raw[cursor:]
    check("*" not in suffix, "Unexpected unparsed Markdown emphasis.")
    parts.append(suffix)
    return "".join(parts), tuple(spans)


def check_reading_paragraphs(reading: str) -> tuple[int, int, int]:
    """Compare the browser HTML with direct source text, emphasis, headings, and breaks."""
    class ParagraphParser(HTMLParser):
        def __init__(self) -> None:
            super().__init__(convert_charrefs=True)
            self.chapter = None
            self.collecting = False
            self.heading = None
            self.buffer: list[str] = []
            self.head_buffer: list[str] = []
            self.open_spans: list[tuple[str, int]] = []
            self.spans: list[tuple[str, int, int]] = []
            self.paragraphs: dict[int, list[tuple]] = {}
            self.titles: dict[int, str] = {}
            self.act_titles: list[str] = []
            self.breaks: Counter[int] = Counter()

        def handle_starttag(self, tag, attrs) -> None:
            attrs = dict(attrs)
            if tag == "h2" and attrs.get("id", "").startswith("chapter-"):
                self.chapter = int(attrs["id"].split("-")[1])
                check(self.chapter not in self.paragraphs, "Duplicate browser chapter anchor.")
                self.paragraphs[self.chapter] = []
                self.heading = "chapter"
                self.head_buffer = []
            elif tag == "h1":
                self.chapter = None
                self.heading = "act"
                self.head_buffer = []
            elif tag == "p" and self.chapter is not None:
                check(not self.collecting, "Nested browser paragraphs.")
                self.collecting = True
                self.buffer = []
                self.open_spans = []
                self.spans = []
            elif self.collecting and tag in {"em", "b"}:
                self.open_spans.append((tag, sum(map(len, self.buffer))))

        def handle_data(self, data) -> None:
            if self.collecting:
                self.buffer.append(data)
            elif self.heading:
                self.head_buffer.append(data)

        def handle_endtag(self, tag) -> None:
            if self.collecting and tag in {"em", "b"}:
                check(bool(self.open_spans), "Unmatched browser emphasis.")
                style, start = self.open_spans.pop()
                check(style == tag, "Improperly nested browser emphasis.")
                self.spans.append((style, start, sum(map(len, self.buffer))))
            elif tag == "p" and self.collecting:
                check(not self.open_spans, "Unclosed browser emphasis.")
                paragraph = "".join(self.buffer)
                self.collecting = False
                if paragraph.strip() == "*   *   *":
                    self.breaks[self.chapter] += 1
                else:
                    check(paragraph == " ".join(paragraph.split()), "Unexpected browser paragraph whitespace.")
                    self.paragraphs[self.chapter].append((paragraph, tuple(sorted(self.spans, key=lambda s: s[1]))))
            elif tag == "h2" and self.heading == "chapter":
                self.titles[self.chapter] = "".join(self.head_buffer)
                self.heading = None
            elif tag == "h1" and self.heading == "act":
                self.act_titles.append("".join(self.head_buffer))
                self.heading = None

    parser = ParagraphParser()
    parser.feed(reading)
    chapters = independent_chapters()
    expected_acts = [f"Act {dict(One='I', Two='II')[c['act'][0]]}: {c['act'][1]}"
                     for c in chapters if c["act"]]
    check(parser.act_titles == expected_acts, "Browser act headings differ from source.")
    paragraphs = emphasis = breaks = 0
    for chapter in chapters:
        number = chapter["number"]
        check(parser.titles.get(number) == chapter["title"], f"Browser heading differs in chapter {number}.")
        expected = []
        source_breaks = 0
        for raw in re.split(r"\n\s*\n", chapter["body"]):
            if not raw.strip():
                continue
            if raw.strip() == "---":
                source_breaks += 1
            else:
                expected.append(markdown_paragraph(raw))
        actual = parser.paragraphs.get(number, [])
        check(actual == expected, f"Browser text or emphasis differs in chapter {number}.")
        check(parser.breaks[number] == source_breaks, f"Browser scene breaks differ in chapter {number}.")
        paragraphs += len(actual)
        emphasis += sum(len(item[1]) for item in actual)
        breaks += source_breaks
    return paragraphs, emphasis, breaks


def check_tts_words(audio: str) -> int:
    """Independently compare every spoken word with direct source; punctuation is not tested."""
    numbers = {str(i): word for i, word in enumerate(
        "zero one two three four five six seven eight nine ten eleven twelve thirteen fourteen fifteen sixteen seventeen".split())}
    numbers.update({"113": "one hundred and thirteen", "115": "one hundred and fifteen",
                    "1879": "eighteen seventy-nine"})
    parts = [TITLE, f"By {AUTHOR}. A novel.", TTS_STATUS]
    for chapter in independent_chapters():
        if chapter["act"]:
            parts.append(f"Act {chapter['act'][0]}. {chapter['act'][1]}.")
        parts.extend((chapter["title"], chapter["body"]))
    original = "\n\n".join(parts)
    unusual = {c for c in original if ord(c) > 127 and c not in "“”‘’—–…"}
    check(not unusual, f"Unreviewed characters in TTS source: {sorted(unusual)}.")
    unknown = set(re.findall(r"\d+", original)) - numbers.keys()
    check(not unknown, f"Unreviewed numeric forms in TTS source: {sorted(unknown)}.")

    def tokens(text: str) -> list[str]:
        text = text.replace("’", "'").replace("‘", "'").replace("–", " to ")
        return re.findall(r"[a-z]+(?:'[a-z]+)?", text.lower())

    original = re.sub(r"\b\d+\b", lambda m: numbers[m[0]], original)
    expected, actual = tokens(original), tokens(audio)
    if expected != actual:
        mismatch = next((i for i, (a, b) in enumerate(zip(expected, actual)) if a != b),
                        min(len(expected), len(actual)))
        raise ValueError(f"TTS word mismatch at token {mismatch + 1}: "
                         f"source {expected[mismatch:mismatch + 5]}, audio {actual[mismatch:mismatch + 5]}.")
    return len(actual)


def compiled_outputs() -> tuple[dict[str, str], int, int, int, int, int, int]:
    c = compiler_module()
    c.SRC = SOURCE
    source_acts = c.split_acts([ch for ch in c.load_chapters() if ch["num"] <= 17])
    source_count = sum(len(re.findall(r"\w+", ch["body"])) for a in source_acts for ch in a["chapters"])

    c.SRC = PROPOSED
    chapters = c.load_chapters()
    acts = c.split_acts(chapters)
    check(len(chapters) == 17 and len(acts) == 2, "Compiler did not find 17 chapters in two acts.")
    check([ch["num"] for a in acts for ch in a["chapters"]] == list(range(1, 18)), "Compiled chapter order changed.")
    proposed_count = sum(len(re.findall(r"\w+", ch["body"])) for a in acts for ch in a["chapters"])
    md = c.build_md(TITLE, AUTHOR, acts)
    html = c.build_html(TITLE, AUTHOR, acts)

    # Two shared compiler rules change ordinary words: /\bam\b/ changes "I am"
    # and "ma'am" to "A M", and /\bNo\.\s/ changes dialogue such as "No. You"
    # to "Number You". This manuscript has no numeric "No." label or clock-time
    # abbreviation. Skip those two rules for this proposal only; do not change the
    # shared compiler or previously delivered files.
    unsafe_rules = {r"\bam\b", r"\bNo\.\s"}
    check(all(sum(pattern == rule for pattern, _ in c.ABBREV) == 1 for rule in unsafe_rules),
          "Expected compiler abbreviation rules changed; review TTS manually.")
    check(not re.search(r"\bNo\.\s*\d|\d\s*a\.?m\.?\b", "\n".join(ch['body'] for ch in chapters), re.I),
          "A numeric No. label or clock abbreviation requires a new TTS review.")
    c.ABBREV = [(pattern, replacement) for pattern, replacement in c.ABBREV if pattern not in unsafe_rules]
    check(c.speechify("I am. No, ma’am.") == "I am. No, ma'am.", "TTS pronoun/honorific regression.")
    check(c.speechify("“No. You can copy it here.”") == '"No. You can copy it here."',
          "TTS ordinary No regression.")
    # Preserve interrupted speech as an ellipsis rather than a false full stop
    # or a dangling comma. This changes only the separate TTS rendering.
    audio_acts = copy.deepcopy(acts)
    for act in audio_acts:
        for chapter in act["chapters"]:
            chapter["body"] = re.sub(r'—(?=[”"])', '…', chapter["body"])
    check(c.speechify("“My horse…”") == '"My horse…"', "TTS interruption regression.")
    audio = c.build_audiobook(TITLE, AUTHOR, audio_acts)
    first, rest = audio.split("\n\n", 1)
    audio = first + "\n\n" + TTS_STATUS + "\n\n" + rest
    check(not re.search(r"\d", audio), "Raw digits remain in the TTS script.")
    check(" A M" not in audio and "[[PAGE_BREAK]]" not in audio, "Unexpected TTS artifacts.")
    tts_words = check_tts_words(audio)

    author_line = f"### {AUTHOR}\n"
    check(md.count(author_line) == 1, "Unexpected Markdown title page.")
    md = md.replace(author_line, author_line + "\n**Separate editorial proposal; unfinished manuscript. All edits await author approval.**\n", 1)

    old_sub = '<p class="sub">1878&ndash;1881</p>'
    new_sub = '<p class="sub">Partial manuscript: 1878&ndash;1880</p>'
    check(html.count(old_sub) == 1, "Unexpected HTML date subtitle.")
    html = html.replace(old_sub, new_sub, 1)
    author_block = f"  <p>{AUTHOR}</p>\n</div>"
    check(html.count(author_block) == 1, "Unexpected HTML title page.")
    html = html.replace(author_block, f'  <p>{AUTHOR}</p>\n  <p class="review-status">{STATUS}</p>\n</div>', 1)
    html = html.replace("</style>", "\n.review-status { font-family: Georgia; font-size: 10pt; line-height: 1.5; margin-top: 24pt; }\n</style>", 1)
    check(md.count("[[PAGE_BREAK]]") == 17 and html.count("[[PAGE_BREAK]]") == 20,
          "The compiler's Google Docs page-token layout changed.")

    reading = html.replace("<p>[[PAGE_BREAK]]</p>", '<div class="page-break" aria-hidden="true"></div>')
    check("[[PAGE_BREAK]]" not in reading, "A page token leaked into the browser reading copy.")
    css = ("\n.page-break { break-before: page; page-break-before: always; }\n"
           "@media screen { body { max-width: 48rem; margin: 2rem auto; padding: 0 1.4rem; } "
           ".page-break { border-top: 1px solid #ddd; margin: 3.5rem 0; } "
           ".title-page { margin-top: 4rem; } h1 { margin-top: 4rem; } }\n"
           "@media print { .page-break { break-before: page; page-break-before: always; } }\n")
    reading = reading.replace("</style>", css + "</style>", 1)
    reading, n = re.subn(r"<h2>Chapter (\d+): (.*?)</h2>",
                         lambda m: f'<h2 id="chapter-{m.group(1)}">Chapter {m.group(1)}: {m.group(2)}</h2>', reading)
    check(n == 17, "Expected 17 chapter headings for the browser reading copy.")
    reading, n = re.subn(r"<li>&nbsp;&nbsp;&nbsp;Chapter (\d+): (.*?)</li>",
                         lambda m: f'<li>&nbsp;&nbsp;&nbsp;<a href="#chapter-{m.group(1)}">Chapter {m.group(1)}: {m.group(2)}</a></li>', reading)
    check(n == 17, "Expected 17 chapter links for the browser reading copy.")
    check([int(n) for n in re.findall(r'<h2 id="chapter-(\d+)">', reading)] == list(range(1, 18)),
          "Browser reading-copy anchors are out of order.")
    paragraphs, emphasis, breaks = check_reading_paragraphs(reading)
    return {"revenue.md": md, "revenue.html": html, "revenue-audiobook.txt": audio,
            "reading-copy.html": reading}, source_count, proposed_count, paragraphs, emphasis, breaks, tts_words


def check_report(files: list[Path], edits: list[dict], source_words: int, proposed_words: int) -> None:
    text = (REVIEW / "SIX-PHASE-REPORT.md").read_text(encoding="utf-8")
    row_pattern = r"^\|\s*(\d{1,2})\.\d+[a-z]?\s*\((\d+)[–-](\d+)\)\s*\|\s*([^|]+)\|[^\n]*"
    rows = [(int(m[1]), int(m[2]), int(m[3]), m[4].strip(), m[0])
            for m in re.finditer(row_pattern, text, re.M)]
    check(len(rows) == 94, "The report must identify 94 semantic units.")
    check(sum(1 + sum(line == "---" for line in p.read_text(encoding="utf-8").splitlines()) for p in files) == 79,
          "The source no longer has 79 explicit Markdown blocks.")
    for p in files:
        ch = int(p.name[:2])
        lines = p.read_text(encoding="utf-8").splitlines()
        coverage: Counter[int] = Counter()
        for number, a, b, _, _ in rows:
            if number == ch:
                check(1 <= a <= b <= len(lines), f"Invalid report range for chapter {ch}.")
                coverage.update(range(a, b + 1))
        for i, line in enumerate(lines, 1):
            if line.strip():
                check(coverage[i] == 1, f"Chapter {ch}, line {i} has report coverage {coverage[i]}.")
    locations = {}
    for e in edits:
        original = (SOURCE / e["file"]).read_text(encoding="utf-8")
        line_no = original.count("\n", 0, original.index(e["before"])) + 1
        locations[e["id"]] = (e["chapter"], line_no)
        containing = [r for r in rows if r[0] == e["chapter"] and r[1] <= line_no <= r[2]]
        check(len(containing) == 1 and "T" in containing[0][3].split("/"),
              f"{e['id']} is not in a report unit classified for targeted revision.")
    for chapter, first, last, _, row in rows:
        for match in re.finditer(r"E(\d{2})(?:[–-]E?(\d{2}))?", row):
            start = int(match[1])
            end = int(match[2]) if match[2] else start
            for n in range(start, end + 1):
                edit_id = f"E{n:02d}"
                check(edit_id in locations, f"Unknown edit reference: {edit_id}.")
                edit_chapter, line_no = locations[edit_id]
                check(edit_chapter == chapter and first <= line_no <= last,
                      f"{edit_id} is referenced outside its source unit.")
    check(f"**{source_words:,} words**" in text and f"**{proposed_words:,}**" in text,
          "Report compiler word counts are stale.")
    headings = re.findall(r"^\| \*\*([A-K]) —", text, re.M)
    check(headings == list("ABCDEFGHIJK"), "The working A–K glossary is incomplete or out of order.")
    decisions = (REVIEW / "AUTHOR-DECISIONS.md").read_text(encoding="utf-8")
    decision_ids = re.findall(r"^\|\s*(E\d{2})\s*\|", decisions, re.M)
    check(Counter(decision_ids) == Counter(e["id"] for e in edits),
          "The author decision sheet does not list every edit exactly once.")
    for document in (REVIEW / "README.md", REVIEW / "STYLE-SHEET.md", REVIEW / "SIX-PHASE-REPORT.md",
                     REVIEW / "AUTHOR-DECISIONS.md"):
        document_text = document.read_text(encoding="utf-8")
        for link in re.findall(r"\]\(([^)]+)\)", document_text):
            if re.match(r"^(?:https?://|mailto:|#)", link):
                continue
            path = link.split("#", 1)[0]
            check((document.parent / path).exists(), f"Broken local link in {document.name}: {link}")


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--build", action="store_true", help="regenerate review outputs after checking all edits")
    args = parser.parse_args()
    try:
        edits, files = read_records()
        outputs, source_words, proposed_words, paragraphs, emphasis, breaks, tts_words = compiled_outputs()
        expected = {REVIEW / "CHANGE-LOG.md": change_log(edits)}
        expected.update({COMPILED / name: content for name, content in outputs.items()})
        check_report(files, edits, source_words, proposed_words)
        if args.build:
            COMPILED.mkdir(parents=True, exist_ok=True)
            for path, content in expected.items():
                path.write_text(content, encoding="utf-8")
            print(f"Regenerated {len(expected)} proposal outputs only.")
        else:
            for path, content in expected.items():
                check(path.exists() and path.read_text(encoding="utf-8") == content,
                      f"Output missing or stale: {path.relative_to(ROOT)}; run with --build after review.")
        print("PASS — 17 source hashes; 51 exact edits replayed; 11 changed and 6 unchanged chapters.")
        print("PASS — 79 source blocks and 94 report units cover every nonblank source line.")
        print(f"PASS — two acts, 17 ordered chapters; {paragraphs:,} browser paragraphs, {emphasis} emphasis spans, and {breaks} scene breaks match the proposed source.")
        print(f"PASS — all {tts_words:,} TTS word tokens match independent source extraction; punctuation and listening still need review.")
        print("PASS — page markers, links, and selected TTS regressions; semantic/legal review remains necessary.")
        print(f"Compiler word counts — source: {source_words:,}; proposal: {proposed_words:,}.")
        print("PASS — change log and compilations match the recorded proposal; local document links resolve.")
        return 0
    except (KeyError, ValueError, OSError, json.JSONDecodeError) as exc:
        print(f"FAILED: {exc}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
