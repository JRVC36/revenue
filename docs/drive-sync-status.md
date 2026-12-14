# Drive and repository reconciliation

**Status: partial.** The repository contains the reconciled working files. Drive contains the review manuscript, TTS script, review alternatives, and two of nine reconciled working documents. The upload service rate-limited the remaining seven; they have **not** been uploaded. See `tools/drive-manifest.json` for actual IDs and the pending list. Do not assume that a successful local build uploads anything.

## Manuscript and review files

- The newer Drive Chapter 1 opening and Chapter 8 land-only notice are now in `manuscript/`; their prior Git versions are preserved in the earlier local commit. Their normalized text and italics were checked against current Drive exports. Chapters 2–12 also matched the individual Drive text in the comparison, except that Chapter 4 has paragraph-break differences.
- The separate [Chapters 1–12 review compilation](https://docs.google.com/document/d/153UxntGxWtVWUMStTxIcYloD4H1zVEY0ua1KIw6Qjs0/edit) contains all twelve chapters. Chapters 9–12 are explicitly labeled as drafts awaiting author review. Its DOCX export matched the twelve source chapter bodies, including emphasis; fifteen page breaks were verified after conversion.
- The separate [Chapters 1–12 TTS script](https://drive.google.com/file/d/1RltXlMaNqvLFDdCwFBeRjnBDJP58Yo8O/view) is text, not generated audio. Its Drive checksum matched the staged file. The two previous eight-chapter TTS files remain in place with updated descriptions; the old eight-chapter compiled Doc remains in place with a review-status notice.
- The [Author Review folder](https://drive.google.com/drive/folders/141SzXKjqGqBC2rz4sb2Aqc2C-pOfgBt6) contains the original veteran-opening query, revised betrayal-first query, unapproved lean Chapter 1, review notes, and provisional Statesville research checkpoint. The lean chapter is an alternative, not the compiled Chapter 1; its exported text and emphasis matched its source. Both queries remain not for submission.
- The earlier six-phase editorial evaluation remains in its original Drive Doc and is preserved in `docs/six-phase-editorial-report.md` as an **historical eight-chapter assessment**, not a current progress claim.

## Working documents

The Drive versions of the canon, audits, outlines, character and historical bibles, research log, and pitch were exported and preserved in `docs/drive-snapshots/` before reconciliation. R-22 and the Gate 1/2 research have been incorporated selectively into the corresponding working files; later Chapter 9–12 continuity, the distinction between a statement and a completed filing, and cautious sentencing and release qualifications were retained. The earlier native Drive documents retain their bodies and now carry sync notices pointing to the reconciled Git files or separate working copies. They are **reference versions**, not identical current mirrors.

The [Reconciled Working Documents folder](https://drive.google.com/drive/folders/1ZVRigNiDx2g8aatmc3B1E4-urXhI9JWe) currently contains:

| Uploaded working copy | Repository source | Check |
|---|---|---|
| [Act Two outline](https://docs.google.com/document/d/144xomGZAeeVCciDgtz62iP9dgzJcZuPfqQhi8JW2oLI/edit) | `docs/act-2-beat-sheet.md` | Exported text matched normalized source tokens. |
| [Character bible](https://docs.google.com/document/d/11Izijo_yQhWQNylxaVIYe3WxjFXUwzfVa5TvkJybkI8/edit) | `docs/bibles/character-bible.md` | Exported text matched normalized source tokens. |

**Seven remaining uploads:**

| Source | Rebuild/staged HTML |
|---|---|
| `canon/canon-v1.md` | `dist/drive/docs/canon-v1.html` |
| `docs/period-audit.md` | `dist/drive/docs/period-audit.html` |
| `docs/research-gaps-and-questions.md` | `dist/drive/docs/research-gaps-and-questions.html` |
| `docs/act-1-beat-sheet.md` | `dist/drive/docs/act-1-beat-sheet.html` |
| `docs/act-1-style-audit.md` | `dist/drive/docs/act-1-style-audit.html` |
| `docs/bibles/historical-context-bible.md` | `dist/drive/docs/historical-context-bible.html` |
| `docs/pitch-and-blurb.md` | `dist/drive/docs/pitch-and-blurb.html` |

To finish after the rate limit clears: compare Drive and Git again for intervening edits, rebuild with `python3 tools/drive_stage.py`, upload those seven as clearly named Google Docs into the working-documents folder, verify their content and formatting, then add their returned IDs to `reconciled_working_docs` and remove them from `pending_reconciled_working_docs` in the manifest. Update the earlier Docs' notices to point to the new copies if desired. Do not duplicate the two already uploaded or overwrite the preserved earlier Docs without checking revisions and comments. Then update this status and the README.

The author style guide, related-documents bible, and vocabulary bible matched the compared Drive text apart from export/formatting artifacts, including the Git-only `lexicon` fence marker needed by the linter. The beta-reader note's wording matched, but the last two numbered prompts export from Drive as separate lists numbered 1 rather than Git's 7 and 8; this formatting divergence has not been changed. Raw DOCX exports are gitignored and can be re-exported if needed.

## Research and review boundaries

Chapters 3, 6, and 7 still contain the earlier direct-agent or statutory-ten-day legal wording; Chapter 4's case identification and the reach of Joshua's mill claim need review too. R-22 selects a fictional collector-channel January summons, not a verified local custody or evidence rule. The omitted Folio 114 alone does not prove fraud. Chapter 9 leaves Margaret's statement with a clerk but does not establish a completed filing or receipt; the extent of forfeiture, actual Statesville practice, criminal penalties, release, and any sale remain open research questions. Do not silently treat the review drafts, factual hypotheses, or old Drive text as approved law.
