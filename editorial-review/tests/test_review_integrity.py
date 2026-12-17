"""Mutation tests for the separate editorial proposal's read-only checks."""
from __future__ import annotations

import importlib.util
import unittest
from pathlib import Path

REVIEW = Path(__file__).resolve().parent.parent
spec = importlib.util.spec_from_file_location("review_builder", REVIEW / "build-and-verify.py")
assert spec is not None and spec.loader is not None
builder = importlib.util.module_from_spec(spec)
spec.loader.exec_module(builder)


class ProposalIntegrityTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        cls.reading = (REVIEW / "compiled" / "reading-copy.html").read_text(encoding="utf-8")
        cls.tts = (REVIEW / "compiled" / "revenue-audiobook.txt").read_text(encoding="utf-8")

    def test_current_browser_copy_matches_direct_source(self) -> None:
        self.assertEqual(builder.check_reading_paragraphs(self.reading), (2214, 44, 62))

    def test_browser_text_change_is_detected(self) -> None:
        original = "A wet plank cracked down at the footbridge."
        self.assertEqual(self.reading.count(original), 1)
        changed = self.reading.replace(original, "A dry plank cracked down at the footbridge.", 1)
        with self.assertRaisesRegex(ValueError, "Browser text or emphasis differs"):
            builder.check_reading_paragraphs(changed)

    def test_lost_italics_are_detected_even_when_visible_text_is_unchanged(self) -> None:
        original = "<em>cut four feet</em>"
        self.assertEqual(self.reading.count(original), 1)
        changed = self.reading.replace(original, "cut four feet", 1)
        with self.assertRaisesRegex(ValueError, "Browser text or emphasis differs"):
            builder.check_reading_paragraphs(changed)

    def test_lost_scene_break_is_detected(self) -> None:
        marker = '<p style="text-align:center">*   *   *</p>'
        self.assertIn(marker, self.reading)
        with self.assertRaisesRegex(ValueError, "Browser scene breaks differ"):
            builder.check_reading_paragraphs(self.reading.replace(marker, "", 1))

    def test_current_tts_word_sequence_and_known_regressions(self) -> None:
        self.assertEqual(builder.check_tts_words(self.tts), 62718)
        self.assertIn('"No. You can copy it here."', self.tts)
        self.assertIn("I am not a county sheriff", self.tts)
        self.assertIn("ma'am", self.tts)
        self.assertIn('"My horse…"', self.tts)
        self.assertNotIn(" A M", self.tts)

    def test_tts_no_to_number_corruption_is_detected(self) -> None:
        original = '"No. You can copy it here."'
        self.assertEqual(self.tts.count(original), 1)
        changed = self.tts.replace(original, '"Number You can copy it here."', 1)
        with self.assertRaisesRegex(ValueError, "TTS word mismatch"):
            builder.check_tts_words(changed)

    def test_a_missing_spoken_sentence_is_detected(self) -> None:
        original = "A wet plank cracked down at the footbridge."
        self.assertEqual(self.tts.count(original), 1)
        with self.assertRaisesRegex(ValueError, "TTS word mismatch"):
            builder.check_tts_words(self.tts.replace(original, "", 1))


if __name__ == "__main__":
    unittest.main()
