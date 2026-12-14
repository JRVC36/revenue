"""Review builds must be scoped and conspicuously distinct from older mirrors."""

import unittest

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
        source = '  ' + source
        result = stage_review.label_html(source)
        self.assertIn('AUTHOR REVIEW COPY', result)
        self.assertIn('Chapters 9–12 are drafts awaiting author review', result)
        self.assertIn('Chapters 9–12: drafts awaiting author review', result)
        self.assertIn('[[PAGE_BREAK]]', result)

    def test_tts_announces_review_status_without_digits(self):
        result = stage_review.label_tts('REVENUE.\n\nAct Two. The Weight of It.\n\nChapter nine.')
        self.assertIn('Chapters nine through twelve are drafts awaiting author review', result)
        self.assertIn('The following chapters are drafts awaiting author review', result)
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

    def test_1_to_13_build_labels_chapter_13_as_unapproved(self):
        html, speech = stage_review.render_review(chapters_through_13(), 13)
        self.assertIn('Chapters 1–13', html)
        self.assertIn('Chapters 9–13 are drafts awaiting author review', html)
        self.assertIn('Chapter 13: Test', html)
        self.assertIn('Chapters nine through thirteen are drafts awaiting author review', speech)
        self.assertIn('Chapter thirteen.', speech)
        self.assertFalse(any(char.isdigit() for char in speech))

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
        self.assertIn('Chapter 13 is an unapproved draft', html)
        self.assertIn('<em>distinctive</em>', html)
        self.assertIn('*   *   *', html)
        self.assertIsNone(stage_review.render_separate_chapter(chapters[:12], 13))
        with self.assertRaises(ValueError):
            stage_review.render_separate_chapter(chapters + [chapters[12]], 13)


if __name__ == '__main__':
    unittest.main()
