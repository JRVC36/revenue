# Reading copies and proposal package

These are generated snapshots, not the chapter files to edit. See the [project index](../docs/project-index.md) for the whole project and the [chapter index](../manuscript/README.md#chapter-index) for source files.

- [REVENUE-full-manuscript.html](REVENUE-full-manuscript.html) and [Markdown](REVENUE-full-manuscript.md) — the revised local 28-chapter main story. The epilogue is unwritten and the new revisions await review. The frozen proposal was not adopted wholesale; see the [revision log](../docs/editorial-revisions.md) for selected overlaps.
- [REVENUE-act-three.html](REVENUE-act-three.html) and [Markdown](REVENUE-act-three.md) — Chapters 18–28 only; see the [quality and continuity checks](../docs/act-3-draft-review.md).
- [REVENUE-editorial-proposal-1-17.zip](REVENUE-editorial-proposal-1-17.zip) — the separate, frozen 51-change proposal and its decision sheet; not the current manuscript. Its selected overlaps and unselected changes are tracked in the revision log. The root-level older `REVENUE-editorial-review.zip` is retained as a historical package.

Rebuild the current reading copies with `python3 tools/build_full_manuscript.py` and `python3 tools/build_act_three.py`; add `--check` to verify without writing. Rebuild or verify the proposal ZIP with `python3 tools/package_editorial_review.py` or `--check`. These commands do not upload to Drive, merge Drive edits, or produce audio.
