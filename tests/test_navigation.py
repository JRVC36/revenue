"""Keep the human-facing map and Drive manifest navigable without network access."""
from __future__ import annotations

import json
import re
import unittest
from pathlib import Path
from urllib.parse import unquote, urlsplit

ROOT = Path(__file__).resolve().parent.parent
GUIDES = [
    ROOT / "README.md",
    ROOT / "docs/project-index.md",
    ROOT / "docs/drive-start-here.md",
    ROOT / "docs/drive-sync-status.md",
    ROOT / "manuscript/README.md",
    ROOT / "deliverables/README.md",
]
LINK_RE = re.compile(r"\]\(([^)]+)\)")


class NavigationTests(unittest.TestCase):
    def test_guide_local_links_exist(self):
        for guide in GUIDES:
            for target in LINK_RE.findall(guide.read_text(encoding="utf-8")):
                parsed = urlsplit(target)
                if parsed.scheme or target.startswith("#"):
                    continue
                path = guide.parent / unquote(parsed.path)
                with self.subTest(guide=guide.name, target=target):
                    self.assertTrue(path.exists(), f"{guide.relative_to(ROOT)}: missing {target}")
                    if parsed.fragment and path.is_file() and path.suffix == ".md":
                        headings = re.findall(r"^#{1,6}\s+(.+?)\s*$", path.read_text(encoding="utf-8"), re.M)
                        slugs = {re.sub(r"[^\w\- ]", "", h.lower()).replace(" ", "-") for h in headings}
                        self.assertIn(parsed.fragment, slugs, f"missing anchor in {target}")

    def test_chapter_index_lists_each_source_once_in_order(self):
        text = (ROOT / "manuscript/README.md").read_text(encoding="utf-8")
        index = text.split("## Chapter index\n", 1)[1].split("**Current drafts:**", 1)[0]
        links = re.findall(r"^- \[(\d{2}) — [^\]]+\]\(([^)]+)\)$", index, re.M)
        sources = sorted(p.name for p in (ROOT / "manuscript").glob("[0-9][0-9]-*.md"))
        self.assertEqual([int(n) for n, _ in links], list(range(1, 29)))
        self.assertEqual([path for _, path in links], sources)

    def test_manifest_folders_and_snapshot_sources_are_consistent(self):
        manifest = json.loads((ROOT / "tools/drive-manifest.json").read_text(encoding="utf-8"))
        folders = manifest["folders"]
        root_id = folders["revenue_root"]["id"]
        keys = ["current_manuscript", "manuscript_chapters", "author_review", "canon_and_docs",
                "original_source_material", "earlier_compilations_and_tts"]
        for number, key in enumerate(keys, 1):
            self.assertTrue(folders[key]["name"].startswith(f"{number:02d} — "))
            self.assertEqual(folders[key]["parent_id"], root_id)
        self.assertEqual(folders["pending_editorial_proposal"]["parent_id"], folders["author_review"]["id"])
        for snapshot in manifest["current_review_snapshots"].values():
            self.assertIn(snapshot["parent_id"], {folders["current_manuscript"]["id"],
                                                  folders["pending_editorial_proposal"]["id"]})
            self.assertTrue((ROOT / snapshot["source"]).is_file())
            self.assertIn(snapshot["id"], snapshot["url"])
        guide = (ROOT / "docs/drive-start-here.md").read_text(encoding="utf-8")
        for key in keys:
            if folders[key].get("drive_cleanup_status") != "trashed":
                self.assertIn(folders[key]["id"], guide)


if __name__ == "__main__":
    unittest.main()
