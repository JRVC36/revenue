# REVENUE — editorial review package

This is a **separate, frozen review proposal** for Chapters **1–17** as they stood when evaluated. Subsequent Act Three drafts are outside its scope and are not included in its reading copy. None of the 51 proposed changes is author-approved merely because it appears here. Chapters 9–13 have the author's qualified primary approval in the source; Chapters 14–17 still await author review. This review does not certify the draft, its legal mechanisms, or the provisional query as submission-ready.

The author authorized multiple edits across beats **in this separate proposal**. The original files in `manuscript/`, the canon, and existing Drive documents have not been replaced.

## Start here

1. **[Six-phase evaluation](SIX-PHASE-REPORT.md)** — executive diagnosis; assessment of every source block and its dramatic units; historical research gates; A–K prose audit; author questions; provisional logline, jacket copy, and query.
2. **[Read the complete proposed manuscript](compiled/reading-copy.html)** — browser-friendly HTML with a linked table of contents and no visible page-break tokens. It includes all 17 chapters, not an invented ending.
3. **[Exact change log](CHANGE-LOG.md)** — all 51 proposals, categorized, with source line numbers and exact before/after fragments. **[Author decision sheet](AUTHOR-DECISIONS.md)** provides a separate place to record acceptance or rejection.
4. **[Living style and continuity sheet](STYLE-SHEET.md)** — voice, POV, geography, chronology, accounts, open questions, and update protocol. This is not approved canon or legal advice.

The 17 individually editable Markdown chapters are in [revised-chapters](revised-chapters/). Changes appear in Chapters 1, 3–9, 11, 14, and 16; Chapters 2, 10, 12, 13, 15, and 17 are byte-for-byte identical to their source files. An unchanged chapter has been assessed, **not** certified historically or finally approved.

## Other formats

| File | Use and caution |
|---|---|
| [revenue.html](compiled/revenue.html) | Import-oriented HTML for Google Docs. It intentionally contains literal `[[PAGE_BREAK]]` markers. After import, convert the markers to page breaks in reverse index order, apply Georgia document-wide, and verify text, paragraph breaks, italics, and font inheritance. It is not the convenient browser version. |
| [revenue.md](compiled/revenue.md) | Editable combined Markdown with the same intentional `[[PAGE_BREAK]]` markers. |
| [revenue-audiobook.txt](compiled/revenue-audiobook.txt) | **Text script, not an audio recording.** Chapter and numeric labels are expanded for text-to-speech. For this proposal only, the build avoids shared compiler rules that incorrectly turn “I am” and “ma’am” into “A M” and dialogue such as “No. You” into “Number You.” The shared tool and earlier Drive TTS files were not modified and may contain these errors. Listen and proof the script before recording. |

Do not replace a native Drive Doc on the basis of this package: first compare that Doc's current revision and comments with the Git source and obtain the author's direction. No Drive document was changed for this review.

## Evidence and reproducibility

- [edits.json](edits.json) records ordered, exact before/after replacements, reasons, chapter identifiers, and A–K tags. [source-sha256.json](source-sha256.json) identifies the 17 source files used for the proposal.
- From the repository root, run `python3 editorial-review/build-and-verify.py` for a **read-only** check: source hashes, all 51 edits replayed in order, unchanged chapters, complete report coverage, compile consistency, chapter order, links, and the reading/TTS outputs. An independent extraction checks the browser copy’s paragraph text, emphasis, headings, and scene breaks, and checks the TTS word sequence against the proposed source. The TTS comparison does not check every punctuation choice or replace proof-listening.
- `python3 editorial-review/build-and-verify.py --build` rebuilds the proposal's change log and compiled files only, after checking the source and edit records. It does not change the original manuscript or shared tools. It will overwrite those generated review files; keep author decisions in [AUTHOR-DECISIONS.md](AUTHOR-DECISIONS.md), which it does not rewrite.
- `python3 -m unittest discover -s editorial-review/tests -v` exercises the proposal verifier, including deliberate in-memory changes to text, emphasis, scene breaks, and TTS words. The tests do not modify the files.
- If a source chapter or proposed chapter is changed later, verification intentionally fails instead of silently applying the old proposal to a different text. Reconcile those changes before rebuilding.

The reviewer also ran the repository tests, the proposal linter, and the readability diagnostic. The 0 BAN / 0 FLAG / 6 NOTE result is a mechanical check, not evidence that historical claims, dialogue, or literary quality are verified.
