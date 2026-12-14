# Drive and repository reconciliation

**Status: the nine reconciled working copies have been created and export-checked.** Git remains the working source, while Drive is a review workspace that can receive newer edits. The copies are snapshots from reconciliation, not a live two-way sync. Compare the relevant Drive revision and comments before any later replacement; a local build never uploads on its own. See `tools/drive-manifest.json` for file IDs.

## Manuscript and review files

- The newer Drive Chapter 1 opening and Chapter 8 land-only notice are in `manuscript/`; their prior Git versions remain in Git history. Their normalized text and italics were checked against Drive exports. Chapters 2–12 also matched the individual Drive text in the comparison, except that Chapter 4 has paragraph-break differences.
- The separate [Chapters 1–12 working compilation](https://docs.google.com/document/d/153UxntGxWtVWUMStTxIcYloD4H1zVEY0ua1KIw6Qjs0/edit) contains twelve chapters and labels Chapters 9–12 reviewed and primarily approved. At its initial export the twelve source chapter bodies, including emphasis, matched. After the status-only edits, a new export confirmed that other paragraph text and italics were unchanged and all fifteen page breaks remained. The compilation was not replaced and does not include Chapter 13.
- [Chapter 13: Johnson City](https://docs.google.com/document/d/1eZrxXsd2BP4OJUdMQy_BKxWZT8p6TLuHStYmPCnTt1o/edit) is a **separate working Doc** in the [Author Review folder](https://drive.google.com/drive/folders/141SzXKjqGqBC2rz4sb2Aqc2C-pOfgBt6). Chapters 9–13 have been reviewed and primarily approved by the author, without final-publication sign-off or resolution of the research gates. Its initial DOCX export matched the staged text and all paragraph and scene breaks; Georgia was set in its exported document styles. A post-update export confirmed that the non-banner paragraphs and italics were unchanged.
- The current [Chapters 1–12 TTS script](https://drive.google.com/file/d/1Lb5LtP5PzN9lENuB6NFaiicy_h6CIxuF/view) is text, not generated audio; its Drive checksum matches the newly staged file. The [pre-approval 1–12 TTS script](https://drive.google.com/file/d/1RltXlMaNqvLFDdCwFBeRjnBDJP58Yo8O/view) is retained and labeled historical because its spoken status is outdated. The previous eight-chapter TTS files and compilation remain historical references.
- The Author Review folder also contains the original veteran-opening query, revised betrayal-first query, unapproved lean Chapter 1, review notes, and provisional Statesville research checkpoint. The lean chapter is an alternative, not the compiled Chapter 1; its exported text and emphasis matched its source. Both queries remain not for submission.
- The earlier six-phase editorial evaluation remains in its original Drive Doc and is preserved in `docs/six-phase-editorial-report.md` as a **historical eight-chapter assessment**, not a current progress claim.

### Build scope

`python3 tools/compile.py` compiles **all** numbered sources, currently Chapters 1–13. `python3 tools/stage_review.py` independently builds and labels **only 1–12**, even when later sources exist, and stages the separate Chapter 13 HTML with its qualified review status. `python3 tools/stage_review.py --through 13` makes a distinct, correctly labeled 1–13 review build locally; it has not been uploaded as a replacement for the 1–12 compilation. Both review ranges are built from the selected sources, not from the potentially broader `dist/revenue.html`. Generated outputs are gitignored and must be rebuilt as needed.

## Working documents

The earlier Drive canon, audits, outlines, bibles, research log, and pitch were exported and preserved in `docs/drive-snapshots/` before reconciliation. R-22 and the Gate 1/2 research were incorporated selectively while the distinction between a statement and a completed land filing, and the cautious sentencing and release qualifications, were retained. The earlier native Docs keep their bodies and carry sync notices; they are reference versions, not identical current mirrors.

The [Reconciled Working Documents folder](https://drive.google.com/drive/folders/1ZVRigNiDx2g8aatmc3B1E4-urXhI9JWe) contains these nine separately created copies:

| Uploaded working copy | Repository source |
|---|---|
| [Canon, including Chapter 13 continuity](https://docs.google.com/document/d/1dYZKzh2r0HH0Gyj9iDrnOu3Z2JeuJ1Pzoi1rl6przns/edit) | `canon/canon-v1.md` |
| [Period audit, including Chapter 13 sources and limits](https://docs.google.com/document/d/1M_F2NdA2bfEXy5Q-H6ck-Z_fz8bdWtAT3GaqWVp02YY/edit) | `docs/period-audit.md` |
| [Act One beat sheet](https://docs.google.com/document/d/1i7loTX0b24qm6lgcQg2zuT1wbNoaYhHNRGTFC6o7Axk/edit) | `docs/act-1-beat-sheet.md` |
| [Act One style audit](https://docs.google.com/document/d/152cYlDDXNCR_UuXojBTNglFfG_-2TBFxMXsWEXrCkz4/edit) | `docs/act-1-style-audit.md` |
| [Act Two outline](https://docs.google.com/document/d/144xomGZAeeVCciDgtz62iP9dgzJcZuPfqQhi8JW2oLI/edit) | `docs/act-2-beat-sheet.md` |
| [Character bible](https://docs.google.com/document/d/11Izijo_yQhWQNylxaVIYe3WxjFXUwzfVa5TvkJybkI8/edit) | `docs/bibles/character-bible.md` |
| [Historical context bible](https://docs.google.com/document/d/1SuJzzp16-MPKeyvGIkDfVQqHgTN3E5pLa-GQ4trkvn0/edit) | `docs/bibles/historical-context-bible.md` |
| [Research gaps and rulings](https://docs.google.com/document/d/1pw097acru-QAISatCu1Wbs2L3OzQizq-ihF-KsqIing/edit) | `docs/research-gaps-and-questions.md` |
| [Pitch and blurb](https://docs.google.com/document/d/1AppwLaQB57y0AkIVaQ5krtfU76F6Nopt4V3eEij_GE8/edit) | `docs/pitch-and-blurb.md` |

At creation, DOCX exports of all nine matched their staged text after whitespace normalization; this is a text check, not a promise that every list, hyperlink, or style round-trips identically. Google converted some dollar-delimited passages to equations in the historical bible and canon. Those passages were repaired in the new Docs, then re-exported: their normalized characters and dollar signs matched the staged sources. The period audit needed no currency repair. The Act Two outline and character bible were uploaded before the Chapter 13 draft; the continuity and provisional research are in the canon and period-audit copies. The canon, audit, outlines, pitch, and review notes later received targeted status-only edits under revision control; post-update exports of the canon and audit matched their staged text after whitespace removal. No originals were replaced.

The author style guide, related-documents bible, and vocabulary bible matched their compared Drive text apart from export/formatting artifacts, including the Git-only `lexicon` fence marker needed by the linter. The beta-reader note's wording matched, but the last two numbered prompts export from Drive as separate lists numbered 1 rather than Git's 7 and 8; this formatting divergence has not been changed. Raw DOCX exports are gitignored and can be re-exported if needed.

## Research and review boundaries

The Chapter 13 period-audit entry separates period medical examples and local-history context from the invented employer, doctor, fee, road stops, and food costs; it does not verify a specific 1879 Johnson City practice. Chapters 3, 6, and 7 still contain earlier direct-agent or statutory-ten-day legal wording; Chapter 4's case identification and the reach of Joshua's mill claim need review too. R-22 selects a fictional collector-channel January summons, not a verified local custody or evidence rule. The omitted Folio 114 alone does not prove fraud. Chapter 9 leaves Margaret's statement with a clerk but does not establish a completed filing or receipt; the extent of forfeiture, actual Statesville practice, criminal penalties, release, and any sale remain open. Do not silently treat review drafts, factual hypotheses, or old Drive text as approved law.
