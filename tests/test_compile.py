"""Regression checks for the manuscript's spoken-word build."""

import re
import unittest

from tools import compile as book_compile


class AudiobookHeadingsTest(unittest.TestCase):
    def test_year_in_chapter_title_is_spelled_out(self):
        acts = [{
            "name": "II",
            "sub": "The Weight of It",
            "chapters": [{
                "title": "Chapter 9: The Term, 1879",
                "body": "The year was 1864.",
            }],
        }]
        result = book_compile.build_audiobook("REVENUE", "Kevin Russell", acts)
        self.assertIn("Chapter nine. The Term, eighteen seventy-nine", result)
        self.assertIn("The year was eighteen sixty-four.", result)
        self.assertIsNone(re.search(r"\d", result))

    def test_numbers_in_other_headings_and_labels_are_spoken(self):
        acts = [{
            "name": "II",
            "sub": "The Year 1879",
            "chapters": [{"title": "Chapter 9: Section 42", "body": "Article 3."}],
        }]
        result = book_compile.build_audiobook("Book 2", "Author 1", acts)
        self.assertIn("Book two. By Author one.", result)
        self.assertIn("Act Two. The Year eighteen seventy-nine.", result)
        self.assertIn("Chapter nine. Section forty-two", result)
        self.assertIn("Article three.", result)
        self.assertIsNone(re.search(r"\d", result))


if __name__ == "__main__":
    unittest.main()
