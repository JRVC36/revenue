#!/usr/bin/env python3
"""Package the separate, unapproved 1–17 editorial proposal without modifying it.

The archive is a snapshot. It contains no canonical manuscript files and no new
approval. Run the proposal verifier separately before relying on its contents.

    python3 tools/package_editorial_review.py           # build the archive
    python3 tools/package_editorial_review.py --check   # compare without writing
"""
from __future__ import annotations

import argparse
import sys
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
REVIEW = ROOT / "editorial-review"
ARCHIVE = ROOT / "deliverables" / "REVENUE-editorial-proposal-1-17.zip"


def sources() -> dict[str, bytes]:
    if not REVIEW.is_dir():
        raise ValueError("The separate editorial-review/ directory is missing")
    files = {}
    for path in sorted(REVIEW.rglob("*")):
        if path.is_file() and "__pycache__" not in path.parts and path.suffix != ".pyc":
            files[path.relative_to(ROOT).as_posix()] = path.read_bytes()
    if "editorial-review/README.md" not in files or "editorial-review/edits.json" not in files:
        raise ValueError("The proposal is missing its README or edit record")
    return files


def build(files: dict[str, bytes]) -> None:
    ARCHIVE.parent.mkdir(parents=True, exist_ok=True)
    with zipfile.ZipFile(ARCHIVE, "w", compression=zipfile.ZIP_DEFLATED, compresslevel=9) as z:
        for name, content in files.items():
            info = zipfile.ZipInfo(name, date_time=(1980, 1, 1, 0, 0, 0))
            info.compress_type = zipfile.ZIP_DEFLATED
            info.external_attr = 0o100644 << 16
            z.writestr(info, content, compress_type=zipfile.ZIP_DEFLATED, compresslevel=9)


def verify(files: dict[str, bytes]) -> None:
    with zipfile.ZipFile(ARCHIVE) as z:
        names = z.namelist()
        if len(names) != len(set(names)) or set(names) != set(files):
            raise ValueError("Archive file list differs from the separate proposal")
        if z.testzip() is not None:
            raise ValueError("Archive integrity check failed")
        for name, content in files.items():
            if z.read(name) != content:
                raise ValueError(f"Archive entry is stale: {name}")


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="compare the archive without writing")
    args = parser.parse_args(argv)
    try:
        files = sources()
        if not args.check:
            build(files)
        verify(files)
    except (OSError, ValueError, zipfile.BadZipFile) as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 1
    print(f"PASS — {len(files)} frozen proposal files match {ARCHIVE.relative_to(ROOT)}; "
          "see the current revision log for overlaps and review status.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
