"""Verify the human-review diff is complete, reproducible and reversible."""
from __future__ import annotations

import importlib.util
import shutil
import subprocess
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
spec = importlib.util.spec_from_file_location("revision_diff", ROOT / "tools/build_revision_diff.py")
assert spec is not None and spec.loader is not None
builder = importlib.util.module_from_spec(spec)
spec.loader.exec_module(builder)


class RevisionDiffTests(unittest.TestCase):
    def test_checked_in_diff_is_current(self):
        self.assertEqual(builder.OUTPUT.read_text(encoding="utf-8"), builder.build_diff())

    def test_diff_reconstructs_and_reverses_all_chapter_bytes(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            shutil.copytree(builder.BASELINE, root / "manuscript")
            patch = builder.build_diff().encode("utf-8")
            subprocess.run(["git", "apply", "-"], input=patch, cwd=root, check=True, capture_output=True)
            for name in builder.chapter_names(builder.CURRENT):
                self.assertEqual((root / "manuscript" / name).read_bytes(),
                                 (builder.CURRENT / name).read_bytes(), name)
            subprocess.run(["git", "apply", "--reverse", "-"], input=patch, cwd=root, check=True, capture_output=True)
            for name in builder.chapter_names(builder.BASELINE):
                self.assertEqual((root / "manuscript" / name).read_bytes(),
                                 (builder.BASELINE / name).read_bytes(), name)

    def test_missing_duplicated_or_nonportable_chapters_are_rejected(self):
        with tempfile.TemporaryDirectory() as tmp:
            current = Path(tmp) / "current"
            shutil.copytree(builder.CURRENT, current)
            chapter = next(current.glob("28-*.md"))
            chapter.unlink()
            with self.assertRaisesRegex(ValueError, "exactly one chapter"):
                builder.build_diff(builder.BASELINE, current)
            shutil.copy(next(builder.CURRENT.glob("28-*.md")), chapter)
            shutil.copy(chapter, current / "28-duplicate.md")
            with self.assertRaisesRegex(ValueError, "exactly one chapter"):
                builder.build_diff(builder.BASELINE, current)
            (current / "28-duplicate.md").unlink()
            chapter.write_bytes(chapter.read_bytes().rstrip(b"\n"))
            with self.assertRaisesRegex(ValueError, "final newline"):
                builder.build_diff(builder.BASELINE, current)


if __name__ == "__main__":
    unittest.main()
