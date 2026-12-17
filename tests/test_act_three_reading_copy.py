"""Integrity checks for the local Act Three reading copies (no network or dependencies)."""
from __future__ import annotations

import importlib.util
import re
import shutil
import tempfile
import unittest
from html.parser import HTMLParser
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
spec = importlib.util.spec_from_file_location("act_three_builder", ROOT / "tools/build_act_three.py")
builder = importlib.util.module_from_spec(spec)
assert spec.loader is not None
spec.loader.exec_module(builder)


class ChapterExtractor(HTMLParser):
    """Read only chapter headings, paragraphs, italic runs, and scene breaks."""
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.current = None
        self.active_tag = None
        self.active_text = []
        self.em_text = None
        self.chapters = {}

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if tag == "section" and "data-chapter" in attrs:
            self.current = int(attrs["data-chapter"])
            self.chapters[self.current] = {"head": "", "paras": [], "em": [], "breaks": 0}
        elif self.current is not None:
            if tag in ("p", "h2"):
                self.active_tag = tag
                self.active_text = []
            elif tag == "em" and self.active_tag == "p":
                self.em_text = []
            elif tag == "div" and "scene-break" in attrs.get("class", "").split():
                self.chapters[self.current]["breaks"] += 1

    def handle_data(self, data):
        if self.active_tag is not None:
            self.active_text.append(data)
        if self.em_text is not None:
            self.em_text.append(data)

    def handle_endtag(self, tag):
        if self.current is None:
            return
        if tag == "em" and self.em_text is not None:
            self.chapters[self.current]["em"].append("".join(self.em_text))
            self.em_text = None
        elif tag == self.active_tag:
            text = "".join(self.active_text)
            if tag == "h2":
                self.chapters[self.current]["head"] = text
            else:
                self.chapters[self.current]["paras"].append(text)
            self.active_tag = None
            self.active_text = []
        elif tag == "section":
            self.current = None


def extract_html(text):
    parser = ChapterExtractor()
    parser.feed(text)
    parser.close()
    return parser.chapters


def independent_source():
    """Extract directly from Markdown instead of the builder's parsed structures."""
    expected = {}
    for path in sorted((ROOT / "manuscript").glob("[0-9][0-9]-*.md")):
        n = int(path.name[:2])
        if n not in range(18, 29):
            continue
        text = path.read_text(encoding="utf-8")
        m = re.search(r"^## (Chapter \d+: .+)$", text, re.M)
        if not m:
            raise AssertionError(f"Missing heading: {path}")
        body = text[m.end():].strip()
        blocks = [re.sub(r"\s+", " ", part).strip()
                  for part in re.split(r"\n\s*\n", body) if part.strip()]
        paras = [re.sub(r"\*([^*]+)\*", r"\1", part)
                 for part in blocks if part != "---"]
        expected[n] = {"head": m.group(1), "paras": paras,
                       "em": re.findall(r"\*([^*\n]+)\*", body),
                       "breaks": sum(part == "---" for part in blocks)}
    return expected


class ActThreeReadingCopyTest(unittest.TestCase):
    def test_html_matches_source_paragraphs_emphasis_and_scene_breaks(self):
        rendered = builder.products()["REVENUE-act-three.html"]
        self.assertEqual(extract_html(rendered), independent_source())
        self.assertNotIn("[[PAGE_BREAK]]", rendered)
        self.assertEqual(list(extract_html(rendered)), list(range(18, 29)))

    def test_detects_a_paragraph_change(self):
        rendered = builder.products()["REVENUE-act-three.html"]
        changed = rendered.replace("The mare lifted her head.", "The mare lowered her head.", 1)
        self.assertNotEqual(extract_html(changed), independent_source())

    def test_markdown_contains_each_unaltered_source_once_and_in_order(self):
        rendered = builder.products()["REVENUE-act-three.md"]
        previous = -1
        for chapter in builder.load_chapters():
            raw = chapter["raw"]
            self.assertEqual(rendered.count(raw), 1)
            current = rendered.index(raw)
            self.assertGreater(current, previous)
            previous = current
        self.assertNotIn("[[PAGE_BREAK]]", rendered)
        self.assertIn("epilogue is not included", rendered)

    def test_missing_or_duplicate_chapter_fails_closed(self):
        with tempfile.TemporaryDirectory() as tmp:
            folder = Path(tmp)
            for source in (ROOT / "manuscript").glob("[0-9][0-9]-*.md"):
                if 18 <= int(source.name[:2]) <= 28:
                    shutil.copy(source, folder / source.name)
            last = next(folder.glob("28-*.md"))
            last.unlink()
            with self.assertRaises(ValueError):
                builder.load_chapters(folder)
            shutil.copy(next((ROOT / "manuscript").glob("28-*.md")), last)
            shutil.copy(next(folder.glob("27-*.md")), folder / "27-duplicate.md")
            with self.assertRaises(ValueError):
                builder.load_chapters(folder)

    def test_current_files_are_reproducible(self):
        for name, expected in builder.products().items():
            path = ROOT / "deliverables" / name
            self.assertTrue(path.is_file(), f"Run tools/build_act_three.py: {path}")
            self.assertEqual(path.read_text(encoding="utf-8"), expected)


if __name__ == "__main__":
    unittest.main()
