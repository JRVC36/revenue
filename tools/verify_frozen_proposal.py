#!/usr/bin/env python3
"""Verify the frozen 1–17 proposal against the preserved pre-revision draft.

This read-only wrapper verifies all 28 snapshot chapters and four reading copies,
then runs the proposal's own verifier against its original 1–17 sources. It does
not approve the proposal, rebuild its outputs, or verify the revised manuscript.
"""
from __future__ import annotations

import argparse
import hashlib
import importlib.util
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SNAPSHOT = ROOT / "snapshots" / "pre-editorial-revisions"
REVIEW = ROOT / "editorial-review"
COPIES = {
    "REVENUE-full-manuscript.html",
    "REVENUE-full-manuscript.md",
    "REVENUE-act-three.html",
    "REVENUE-act-three.md",
}


def verify_snapshot(snapshot: Path = SNAPSHOT, review: Path = REVIEW) -> None:
    manifest = json.loads((snapshot / "sha256.json").read_text(encoding="utf-8"))
    if not isinstance(manifest, dict):
        raise ValueError("Snapshot manifest must be an object")
    chapters = sorted((snapshot / "manuscript").glob("[0-9][0-9]-*.md"))
    if len(chapters) != 28 or [int(p.name[:2]) for p in chapters] != list(range(1, 29)):
        raise ValueError("Snapshot must have exactly one chapter for each number 1–28")
    copy_paths = [snapshot / "reading-copies" / name for name in sorted(COPIES)]
    actual_files = {
        p.relative_to(snapshot).as_posix()
        for folder in (snapshot / "manuscript", snapshot / "reading-copies")
        for p in folder.rglob("*") if p.is_file()
    }
    expected_files = {p.relative_to(snapshot).as_posix() for p in chapters + copy_paths}
    if set(manifest) != expected_files or actual_files != expected_files:
        raise ValueError("Snapshot files and manifest do not match the required 28 chapters and four copies")
    for relative, expected in manifest.items():
        path = snapshot / relative
        digest = hashlib.sha256(path.read_bytes()).hexdigest()
        if digest != expected:
            raise ValueError(f"Snapshot checksum mismatch: {relative}")
    proposal_hashes = json.loads((review / "source-sha256.json").read_text(encoding="utf-8"))
    first_seventeen = {p.name: manifest[p.relative_to(snapshot).as_posix()] for p in chapters[:17]}
    if proposal_hashes != first_seventeen:
        raise ValueError("Frozen proposal source hashes differ from the pre-revision snapshot")


def main() -> int:
    argparse.ArgumentParser(description=__doc__).parse_args()  # No --build option: always read-only.
    try:
        verify_snapshot()
        path = REVIEW / "build-and-verify.py"
        spec = importlib.util.spec_from_file_location("frozen_revenue_review", path)
        if spec is None or spec.loader is None:
            raise ValueError("Cannot load the frozen proposal verifier")
        verifier = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(verifier)
        verifier.SOURCE = SNAPSHOT / "manuscript"
        print("PASS — 28 snapshot chapters and four reading copies match their recorded hashes.")
        print("Verifying the separate proposal against its pre-revision baseline, not current manuscript/.")
        return verifier.main()
    except (OSError, ValueError, json.JSONDecodeError) as exc:
        print(f"FAILED: {exc}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
