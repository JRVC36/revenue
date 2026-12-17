"""Working builds must be scoped and preserve the author's qualified review status."""

import contextlib
import io
from pathlib import Path
import tempfile
import unittest
from unittest import mock

from tools import stage_review


def chapters_through_13():
    chapters = []
    for number in range(1, 14):
        heading = ""
        if number == 1:
            heading = "# Act One: The First Act\n\n"
        elif number == 9:
            heading = "# Act Two: The Weight of It\n\n"
        chapters.append({
            "num": number,
            "title": f"Chapter {number}: Test",
            "body": heading + ("Thirteen's *distinctive* scene.\n\n---\n\nAfter." if number == 13
                               else f"Text for chapter {number}."),
        })
    return chapters


class ReviewLabelsTest(unittest.TestCase):
    def test_html_labels_title_page_and_act_two_without_removing_page_markers(self):
        source = (
            '<p>Kevin Russell</p>\n</div>\n<p>[[PAGE_BREAK]]</p>\n'
            '<h1>Act II: The Weight of It</h1>'
        )
        # The production compiler indents the author line by two spaces.
        result = stage_review.label_html('  ' + source)
        self.assertIn('WORKING COPY', result)
        self.assertIn('Prior versions of chapters 9–12 were reviewed and primarily approved by the author', result)
        self.assertEqual(result.count('any subsequent changes await review'), 2)
        self.assertIn('historical and legal research remains open', result.lower())
        self.assertNotIn('awaiting author review', result)
        self.assertIn('[[PAGE_BREAK]]', result)

    def test_tts_announces_qualified_status_without_digits(self):
        result = stage_review.label_tts('REVENUE.\n\nAct Two. The Weight of It.\n\nChapter nine.')
        status = 'Prior versions of chapters nine through twelve were reviewed and primarily approved by the author; any subsequent changes await review'
        self.assertEqual(result.count(status), 2)
        self.assertIn('Historical and legal research remains open', result)
        self.assertNotIn('awaiting author review', result)
        self.assertFalse(any(char.isdigit() for char in result))

    def test_unexpected_layout_fails_closed(self):
        with self.assertRaises(ValueError):
            stage_review.label_html('REVENUE')
        with self.assertRaises(ValueError):
            stage_review.label_tts('REVENUE')

    def test_1_to_12_build_excludes_13_even_when_later_source_exists(self):
        chapters = chapters_through_13()
        html, speech = stage_review.render_review(chapters, 12)
        self.assertIn('Chapters 1–12', html)
        self.assertNotIn('Chapter 13: Test', html)
        self.assertNotIn("Thirteen's", html)
        self.assertNotIn('Chapter thirteen.', speech)
        # The compiler's act splitting must not mutate inputs needed by another build.
        self.assertTrue(chapters[8]['body'].startswith('# Act Two:'))

    def test_1_to_13_build_includes_qualified_chapter_13_status(self):
        html, speech = stage_review.render_review(chapters_through_13(), 13)
        self.assertIn('Chapters 1–13', html)
        self.assertIn('Prior versions of chapters 9–13 were reviewed and primarily approved', html)
        self.assertIn('Chapter 13: Test', html)
        self.assertIn('Prior versions of chapters nine through thirteen were reviewed and primarily approved', speech)
        self.assertIn('Chapter thirteen.', speech)
        self.assertFalse(any(char.isdigit() for char in speech))

    def test_single_reviewed_chapter_is_labeled_in_singular(self):
        html, speech = stage_review.render_review(chapters_through_13(), 9)
        self.assertIn('Prior versions of chapter 9 were reviewed and primarily approved', html)
        self.assertIn('Prior versions of chapter nine were reviewed and primarily approved', speech)
        self.assertNotIn('Chapters 9–13', html)

    def test_later_chapters_are_not_silently_labeled_approved(self):
        chapters = chapters_through_13()
        for number in (14, 15):
            chapters.append({"num": number, "title": f"Chapter {number}: Test", "body": "Later."})
        html, speech = stage_review.render_review(chapters, 14)
        self.assertIn('Prior versions of chapters 9–13 were reviewed and primarily approved', html)
        self.assertIn('Chapter 14 awaits author review', html)
        self.assertIn('Chapter fourteen awaits author review', speech)
        self.assertNotIn('Chapters 9–14 have been reviewed', html)
        html, speech = stage_review.render_review(chapters, 15)
        self.assertIn('Chapters 14–15 await author review', html)
        self.assertIn('Chapters fourteen through fifteen await author review', speech)
        self.assertFalse(any(char.isdigit() for char in speech))
        self.assertIn('Chapter 14 awaits author review', stage_review.render_separate_chapter(chapters, 14))

    def test_1_to_17_keeps_later_drafts_pending_and_excludes_18(self):
        chapters = chapters_through_13()
        for number in range(14, 19):
            chapters.append({"num": number, "title": f"Chapter {number}: Test", "body": "Later."})
        html, speech = stage_review.render_review(chapters, 17)
        self.assertIn('Prior versions of chapters 9–13 were reviewed and primarily approved', html)
        self.assertIn('Chapters 14–17 await author review', html)
        self.assertIn('Chapters fourteen through seventeen await author review', speech)
        self.assertIn('Chapter 17: Test', html)
        self.assertIn('Chapter seventeen.', speech)
        self.assertNotIn('Chapter 18: Test', html)
        self.assertNotIn('Chapter eighteen.', speech)
        self.assertNotIn('Chapters 9–17 have been reviewed', html)
        self.assertFalse(any(char.isdigit() for char in speech))
        self.assertIn('Chapter 17 awaits author review', stage_review.render_separate_chapter(chapters, 17))

    def test_scoped_build_stages_only_selected_later_standalones(self):
        chapters = chapters_through_13()
        for number in range(14, 19):
            chapters.append({"num": number, "title": f"Chapter {number}: Test", "body": "Later."})
        with tempfile.TemporaryDirectory() as tmp:
            with mock.patch.object(stage_review, "ROOT", Path(tmp)), \
                 mock.patch.object(stage_review.book_compile, "load_chapters", return_value=chapters), \
                 contextlib.redirect_stdout(io.StringIO()):
                self.assertEqual(stage_review.main(["--through", "17"]), 0)
            output = Path(tmp) / "dist" / "drive"
            for number in range(13, 18):
                chapter = (output / f"chapter-{number:02d}-author-review.html").read_text()
                if number == 13:
                    self.assertIn("was reviewed and primarily approved", chapter)
                    self.assertIn("any subsequent changes await review", chapter)
                else:
                    self.assertIn(f"Chapter {number} awaits author review", chapter)
            self.assertFalse((output / "chapter-18-author-review.html").exists())

    def test_gap_duplicate_or_invalid_range_fails_closed(self):
        chapters = chapters_through_13()
        with self.assertRaises(ValueError):
            stage_review.render_review(chapters[:10] + chapters[11:], 12)
        with self.assertRaises(ValueError):
            stage_review.render_review(chapters[:10] + [chapters[9]] + chapters[10:], 12)
        with self.assertRaises(ValueError):
            stage_review.render_review(chapters, 8)

    def test_standalone_chapter_is_marked_and_keeps_formatting(self):
        chapters = chapters_through_13()
        html = stage_review.render_separate_chapter(chapters, 13)
        self.assertIn('A prior version of Chapter 13 was reviewed and primarily approved by the author', html)
        self.assertIn('any subsequent changes await review', html)
        self.assertIn('Historical research remains open', html)
        self.assertIn('<em>distinctive</em>', html)
        self.assertIn('*   *   *', html)
        self.assertIsNone(stage_review.render_separate_chapter(chapters[:12], 13))
        with self.assertRaises(ValueError):
            stage_review.render_separate_chapter(chapters + [chapters[12]], 13)


if __name__ == '__main__':
    unittest.main()
