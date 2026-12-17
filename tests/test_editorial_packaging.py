"""The proposal ZIP is reproducible, complete, separate, and checked for staleness."""
from __future__ import annotations

import importlib.util
import tempfile
import unittest
import zipfile
from pathlib import Path
from unittest import mock

ROOT = Path(__file__).resolve().parent.parent
spec = importlib.util.spec_from_file_location("editorial_package", ROOT / "tools/package_editorial_review.py")
packager = importlib.util.module_from_spec(spec)
assert spec.loader is not None
spec.loader.exec_module(packager)


class EditorialPackagingTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.root = Path(self.tmp.name)
        self.review = self.root / "editorial-review"
        self.archive = self.root / "deliverables" / "proposal.zip"
        self.review.mkdir()
        (self.review / "README.md").write_text("Pending, not approved.\n", encoding="utf-8")
        (self.review / "edits.json").write_text("{}\n", encoding="utf-8")
        (self.review / "compiled").mkdir()
        (self.review / "compiled" / "reading-copy.html").write_text("<p>Review</p>\n", encoding="utf-8")
        (self.review / "__pycache__").mkdir()
        (self.review / "__pycache__" / "ignore.pyc").write_bytes(b"cache")
        self.patches = mock.patch.multiple(packager, ROOT=self.root, REVIEW=self.review, ARCHIVE=self.archive)
        self.patches.start()
        self.addCleanup(self.patches.stop)

    def test_archive_is_deterministic_and_contains_only_review_files(self):
        files = packager.sources()
        packager.build(files)
        first = self.archive.read_bytes()
        packager.verify(files)
        packager.build(files)
        self.assertEqual(self.archive.read_bytes(), first)
        with zipfile.ZipFile(self.archive) as archive:
            self.assertEqual(set(archive.namelist()), {
                "editorial-review/README.md",
                "editorial-review/edits.json",
                "editorial-review/compiled/reading-copy.html",
            })
            self.assertEqual(archive.read("editorial-review/README.md"), b"Pending, not approved.\n")

    def test_check_detects_changed_or_new_source(self):
        packager.build(packager.sources())
        (self.review / "README.md").write_text("Changed\n", encoding="utf-8")
        with self.assertRaisesRegex(ValueError, "stale"):
            packager.verify(packager.sources())
        (self.review / "new.md").write_text("new\n", encoding="utf-8")
        with self.assertRaisesRegex(ValueError, "file list"):
            packager.verify(packager.sources())

    def test_missing_proposal_metadata_is_rejected(self):
        (self.review / "edits.json").unlink()
        with self.assertRaisesRegex(ValueError, "missing"):
            packager.sources()

    def test_corrupt_archive_is_rejected(self):
        files = packager.sources()
        self.archive.parent.mkdir()
        self.archive.write_bytes(b"not a zip")
        with self.assertRaises(zipfile.BadZipFile):
            packager.verify(files)


if __name__ == "__main__":
    unittest.main()
