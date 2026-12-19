"""Independent source-to-reading-copy checks; no network or third-party libraries."""
from __future__ import annotations

import importlib.util
import re
import shutil
import tempfile
import unittest
from html.parser import HTMLParser
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
spec = importlib.util.spec_from_file_location("full_manuscript_builder", ROOT / "tools/build_full_manuscript.py")
builder = importlib.util.module_from_spec(spec)
assert spec.loader is not None
spec.loader.exec_module(builder)


class ReadingCopyParser(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.chapters = {}
        self.current = None
        self.tag = None
        self.text = []
        self.em_text = None
        self.emphasis = []
        self.is_break = False
        self.acts = []
        self.act = None

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if tag == "h1" and attrs.get("class") == "act-title":
            self.act = []
        if tag == "section" and "data-chapter" in attrs:
            n = int(attrs["data-chapter"])
            if n in self.chapters:
                raise AssertionError(f"Duplicate HTML chapter {n}")
            self.current = n
            self.chapters[n] = {"heading": "", "blocks": []}
        elif self.current is not None:
            if tag in ("p", "h2"):
                self.tag = tag
                self.text = []
                self.emphasis = []
                self.is_break = "scene-break" in attrs.get("class", "").split()
            elif tag == "em" and self.tag == "p":
                self.em_text = []

    def handle_data(self, data):
        if self.act is not None:
            self.act.append(data)
        if self.tag:
            self.text.append(data)
        if self.em_text is not None:
            self.em_text.append(data)

    def handle_endtag(self, tag):
        if tag == "h1" and self.act is not None:
            self.acts.append("".join(self.act))
            self.act = None
        if self.current is None:
            return
        if tag == "em" and self.em_text is not None:
            self.emphasis.append("".join(self.em_text))
            self.em_text = None
        elif tag == self.tag:
            text = "".join(self.text)
            if tag == "h2":
                self.chapters[self.current]["heading"] = text
            elif self.is_break:
                self.chapters[self.current]["blocks"].append(("scene", "", ()))
            else:
                self.chapters[self.current]["blocks"].append(("paragraph", text, tuple(self.emphasis)))
            self.tag = None
        elif tag == "section":
            self.current = None


def html_parts(text):
    parser = ReadingCopyParser()
    parser.feed(text)
    parser.close()
    return parser


def expected_from_sources():
    expected = {}
    for path in sorted((ROOT / "manuscript").glob("[0-9][0-9]-*.md")):
        n = int(path.name[:2])
        text = path.read_text(encoding="utf-8")
        heading = re.search(r"^## (Chapter \d+: .+)$", text, re.M)
        if not heading:
            raise AssertionError(f"Missing heading: {path}")
        blocks = []
        for chunk in re.split(r"\n\s*\n", text[heading.end():].strip()):
            chunk = re.sub(r"\s+", " ", chunk).strip()
            if chunk == "---":
                blocks.append(("scene", "", ()))
            else:
                italics = tuple(re.findall(r"\*([^*\n]+)\*", chunk))
                visible = re.sub(r"\*([^*\n]+)\*", r"\1", chunk)
                blocks.append(("paragraph", visible, italics))
        expected[n] = {"heading": heading.group(1), "blocks": blocks}
    return expected


class FullManuscriptTest(unittest.TestCase):
    def test_html_matches_sources_paragraphs_italics_and_break_positions(self):
        text = builder.products()["REVENUE-full-manuscript.html"]
        actual = html_parts(text)
        self.assertEqual(actual.chapters, expected_from_sources())
        self.assertEqual(list(actual.chapters), list(range(1, 29)))
        self.assertEqual(actual.acts, [builder.ACTS[n] for n in (1, 9, 18)])
        self.assertNotIn("[[PAGE_BREAK]]", text)

    def test_detects_visible_text_italics_and_scene_break_corruption(self):
        text = builder.products()["REVENUE-full-manuscript.html"]
        expected = expected_from_sources()
        changed = text.replace("The mare lifted her head.", "The mare lowered her head.", 1)
        self.assertNotEqual(html_parts(changed).chapters, expected)
        changed = text.replace("<em>", "<span>", 1).replace("</em>", "</span>", 1)
        self.assertNotEqual(html_parts(changed).chapters, expected)
        changed = text.replace('class="scene-break"', 'class="not-a-scene-break"', 1)
        self.assertNotEqual(html_parts(changed).chapters, expected)

    def test_markdown_contains_all_unaltered_sources_once_in_order(self):
        text = builder.products()["REVENUE-full-manuscript.md"]
        previous = -1
        for ch in builder.load_chapters():
            self.assertEqual(text.count(ch["raw"]), 1)
            pos = text.index(ch["raw"])
            self.assertGreater(pos, previous)
            previous = pos
        self.assertIn("not adopted wholesale", text)
        self.assertIn("some changes overlap", text)
        self.assertIn("documentary epilogue is a new draft", text)
        epilogue = builder.load_epilogue()
        self.assertEqual(text.count(epilogue["raw"]), 1)
        self.assertGreater(text.index(epilogue["raw"]), previous)
        self.assertIn("prior versions", text.lower())
        self.assertNotIn("[[PAGE_BREAK]]", text)

    def test_epilogue_is_three_documents_after_chapter_28(self):
        source = builder.load_epilogue()
        self.assertEqual(source["blocks"].count("---"), 2)
        html = builder.products()["REVENUE-full-manuscript.html"]
        self.assertGreater(html.index('<section class="chapter" id="epilogue">'),
                           html.index('data-chapter="28"'))
        for phrase in ("Elisha Councill", "the tract remains in contest", "person unknown",
                       "In 1877", "CHAP. IV.—HOW HE SAVED HIS BROTHER, AND THE GOLD OF THE GOVERNMENT."):
            self.assertIn(phrase, html)

    def test_rejects_missing_duplicate_and_incorrect_act_heading(self):
        with tempfile.TemporaryDirectory() as tmp:
            folder = Path(tmp)
            for src in (ROOT / "manuscript").glob("[0-9][0-9]-*.md"):
                shutil.copy(src, folder / src.name)
            last = next(folder.glob("28-*.md"))
            last.unlink()
            with self.assertRaises(ValueError):
                builder.load_chapters(folder)
            shutil.copy(next((ROOT / "manuscript").glob("28-*.md")), last)
            duplicate = folder / "27-duplicate.md"
            shutil.copy(next(folder.glob("27-*.md")), duplicate)
            with self.assertRaises(ValueError):
                builder.load_chapters(folder)
            duplicate.unlink()
            ninth = next(folder.glob("09-*.md"))
            ninth.write_text(ninth.read_text().replace("# Act Two:", "# Act Three:", 1))
            with self.assertRaises(ValueError):
                builder.load_chapters(folder)

    def test_checked_in_reading_copies_are_reproducible(self):
        for name, expected in builder.products().items():
            self.assertEqual((ROOT / "deliverables" / name).read_text(encoding="utf-8"), expected)


if __name__ == "__main__":
    unittest.main()
