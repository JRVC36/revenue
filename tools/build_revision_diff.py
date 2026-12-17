#!/usr/bin/env python3
"""Build or verify the exact chapter diff from the preserved pre-revision draft.

    python3 tools/build_revision_diff.py         # write docs/editorial-revisions.patch
    python3 tools/build_revision_diff.py --check # verify it without writing

Only the diff is written; neither baseline nor chapter source is modified.
"""
from __future__ import annotations

import argparse
import difflib
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
BASELINE = ROOT / "snapshots/pre-editorial-revisions/manuscript"
CURRENT = ROOT / "manuscript"
OUTPUT = ROOT / "docs/editorial-revisions.patch"


def chapter_names(directory: Path) -> list[str]:
    names = sorted(p.name for p in directory.glob("[0-9][0-9]-*.md"))
    if len(names) != 28 or [int(name[:2]) for name in names] != list(range(1, 29)):
        raise ValueError(f"Expected exactly one chapter 1–28 in {directory}")
    return names


def chapter_lines(path: Path) -> list[str]:
    text = path.read_bytes().decode("utf-8")
    if not text.endswith("\n") or "\r" in text:
        raise ValueError(f"Chapter requires LF line endings and a final newline: {path}")
    return text.splitlines(keepends=True)


def build_diff(baseline: Path = BASELINE, current: Path = CURRENT) -> str:
    names = chapter_names(baseline)
    if names != chapter_names(current):
        raise ValueError("Current and preserved chapter names differ")
    output = []
    for name in names:
        before = chapter_lines(baseline / name)
        after = chapter_lines(current / name)
        output.extend(difflib.unified_diff(before, after,
                      fromfile=f"a/manuscript/{name}", tofile=f"b/manuscript/{name}"))
    if not output:
        raise ValueError("No revision changes found")
    return "".join(output)


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="check existing diff without writing")
    args = parser.parse_args(argv)
    try:
        result = build_diff()
        if args.check:
            if not OUTPUT.is_file() or OUTPUT.read_text(encoding="utf-8") != result:
                raise ValueError("Exact revision diff is missing or stale")
            print("PASS — exact revision diff matches the preserved baseline and current chapter sources.")
        else:
            OUTPUT.write_text(result, encoding="utf-8")
            print(f"Wrote {OUTPUT.relative_to(ROOT)}; chapter sources and snapshot were not changed.")
    except (OSError, ValueError) as exc:
        print(f"FAILED: {exc}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
