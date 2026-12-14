"""Review builds must be conspicuously distinct from the older Act One mirrors."""

import unittest

from tools import stage_review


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


if __name__ == '__main__':
    unittest.main()
