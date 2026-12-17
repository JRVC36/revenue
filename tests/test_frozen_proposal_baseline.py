"""The frozen proposal must remain verifiable against its own preserved baseline."""
from __future__ import annotations

import hashlib
import importlib.util
import json
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
spec = importlib.util.spec_from_file_location("frozen_proposal_wrapper", ROOT / "tools/verify_frozen_proposal.py")
assert spec is not None and spec.loader is not None
wrapper = importlib.util.module_from_spec(spec)
spec.loader.exec_module(wrapper)


class FrozenProposalBaselineTests(unittest.TestCase):
    def test_preserved_snapshot_hashes_and_proposal_sources(self):
        wrapper.verify_snapshot()

    def test_changed_reading_copy_is_detected(self):
        with tempfile.TemporaryDirectory() as tmp:
            snapshot = Path(tmp) / "snapshot"
            shutil.copytree(wrapper.SNAPSHOT, snapshot)
            path = snapshot / "reading-copies" / "REVENUE-act-three.md"
            path.write_bytes(path.read_bytes() + b"changed\n")
            with self.assertRaisesRegex(ValueError, "checksum mismatch"):
                wrapper.verify_snapshot(snapshot)

    def test_frozen_proposal_hashes_detect_rewritten_snapshot_manifest(self):
        with tempfile.TemporaryDirectory() as tmp:
            snapshot = Path(tmp) / "snapshot"
            shutil.copytree(wrapper.SNAPSHOT, snapshot)
            path = next((snapshot / "manuscript").glob("01-*.md"))
            path.write_bytes(path.read_bytes() + b"changed\n")
            manifest_path = snapshot / "sha256.json"
            manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
            manifest[path.relative_to(snapshot).as_posix()] = hashlib.sha256(path.read_bytes()).hexdigest()
            manifest_path.write_text(json.dumps(manifest), encoding="utf-8")
            with self.assertRaisesRegex(ValueError, "proposal source hashes differ"):
                wrapper.verify_snapshot(snapshot)

    def test_extra_snapshot_file_is_rejected(self):
        with tempfile.TemporaryDirectory() as tmp:
            snapshot = Path(tmp) / "snapshot"
            shutil.copytree(wrapper.SNAPSHOT, snapshot)
            (snapshot / "manuscript" / "extra.md").write_text("unexpected", encoding="utf-8")
            with self.assertRaisesRegex(ValueError, "files and manifest"):
                wrapper.verify_snapshot(snapshot)

    def test_wrapper_is_read_only_and_runs_the_frozen_verifier(self):
        script = ROOT / "tools/verify_frozen_proposal.py"
        result = subprocess.run([sys.executable, str(script)], cwd=ROOT, capture_output=True, text=True)
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn("51 exact edits replayed", result.stdout)
        rejected = subprocess.run([sys.executable, str(script), "--build"], cwd=ROOT, capture_output=True, text=True)
        self.assertNotEqual(rejected.returncode, 0)
        self.assertIn("unrecognized arguments", rejected.stderr)


if __name__ == "__main__":
    unittest.main()
