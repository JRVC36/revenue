# REVENUE — Project Index

A guide to the repository and its corresponding Drive workspace. The main story is drafted through Chapter 28 and locally revised; the documentary epilogue is drafted locally and awaits review. Prior versions of Chapters 9–13 received qualified primary approval; other revisions remain under review except for specific decisions in the revision log. Chapters 14–28 await broader author review. Historical and legal questions remain open.

## Start reading

| I want to… | Open | What it is |
|---|---|---|
| Read the whole story | [Chapters 1–28 in a browser](../deliverables/REVENUE-full-manuscript.html) · [Markdown](../deliverables/REVENUE-full-manuscript.md) | Local reading copies built from the current chapter sources. |
| Find the earlier Drive copy | [Google Doc, Chapters 1–28](https://docs.google.com/document/d/1137eja4V9hT0xZzPArpA74Buexx8amAp8nlW3zke548/edit) · [Drive Start Here](https://docs.google.com/document/d/1hJipzxkbnWDz7w9uF1cNUiF16FrHRm8U43eGgrZk-KY/edit) | Pre-revision snapshots, not a live sync. The earlier export matched the preserved source text, breaks and italics; later edits and visual layout were not checked. |
| Read just the ending | [Act Three, Chapters 18–28](../deliverables/REVENUE-act-three.html) · [Markdown](../deliverables/REVENUE-act-three.md) | Local reading copies and [chapter checks](act-3-draft-review.md). |
| Edit a chapter | [Chapter index and source files](../manuscript/README.md#chapter-index) | The numbered files in `manuscript/` are the Git working source. Compare any Drive edits or comments first. |
| Review the local revision | [Revision log](editorial-revisions.md) · [exact diff](editorial-revisions.patch) · [pre-revision snapshot](../snapshots/pre-editorial-revisions/README.md) | Changed chapters, selected overlaps, continuity checks, and open research. |
| Review the frozen 1–17 proposal | [Proposal guide](../editorial-review/README.md) · [decision sheet](../editorial-review/AUTHOR-DECISIONS.md) · [change log](../editorial-review/CHANGE-LOG.md) · [proposed reading copy](../editorial-review/compiled/reading-copy.html) | Historical 51-edit proposal; not approved wholesale. The local pass initially included 44 overlaps; five now have further adaptations, and E42 was later reversed at the author's direction. The toll rephrasing related to E01 is independent. |
| Download the proposal | [Current proposal ZIP](../deliverables/REVENUE-editorial-proposal-1-17.zip) · [Drive proposal folder](https://drive.google.com/drive/folders/11riOP7VUs7knUb6xi3Rml9JVgK8aMzVY) | The ZIP is a snapshot of `editorial-review/`, not approved source. |

## Writing, research, and review

- **Working canon and craft:** [canon and rulings](../canon/canon-v1.md), [author style guide](author-style-guide.md), and [character, historical, vocabulary, and document bibles](bibles/).
- **Planning:** [Act One beat sheet](act-1-beat-sheet.md), [Act Two outline](act-2-beat-sheet.md), and the [preserved original outline](outline-v1-verbatim.md). Plans may predate later draft decisions.
- **Review ledgers:** [Act One style audit](act-1-style-audit.md), [Act Two Chapters 14–17](act-2-draft-review.md), and [Act Three Chapters 18–28](act-3-draft-review.md). The Act Three handoff records the Drive state at drafting time; the later organization added separate snapshots.
- **Historical and legal research:** [period audit](period-audit.md), [research gaps and questions](research-gaps-and-questions.md), and [provisional Statesville checkpoint](statesville-land-claim-research.md). These distinguish research leads, invention, and unresolved issues.
- **Other alternatives:** [revision drafts](revision-drafts/) contain a lean Chapter 1 and query alternatives, not approved replacements. The [original query](query-letter.md) is not submission-ready.
- **Historical references:** [earlier Drive snapshots](drive-snapshots/) and the [eight-chapter evaluation](six-phase-editorial-report.md) preserve earlier states; do not mistake them for current working documents. The older root `REVENUE-editorial-review.zip` is retained as a historical package; use the explicitly named proposal ZIP above for the current packaged snapshot.

## Drive map and safety

[Revenue Drive folder](https://drive.google.com/drive/folders/1DrJTs0lwEmSxP9cPnxpXOgtRiGoNfmh-) contains a Start Here document and numbered folders for the combined manuscript, individual chapters, author review, research, original material, and earlier compilations. See the [Drive map and verification notes](drive-sync-status.md) and [machine-readable manifest](../tools/drive-manifest.json) for exact locations and IDs.

**Git and Drive do not synchronize automatically.** Combined reading copies were generated from Git, without merging edits, suggestions, or comments made in individual Docs. Check Drive revisions and comments before replacing anything; a local rebuild does not upload. Existing documents remain separate.

## Rebuild and check

```bash
python3 tools/build_full_manuscript.py           # rebuild 1–28 local copies
python3 tools/build_full_manuscript.py --check   # detect missing or stale copies
python3 tools/build_act_three.py --check         # check 18–28 copies
python3 tools/verify_google_doc_export.py path/to/export.docx --text path/to/export.txt # compare with current source
python3 tools/verify_google_doc_export.py path/to/export.docx --source snapshots/pre-editorial-revisions/manuscript # compare prior baseline
python3 tools/verify_frozen_proposal.py          # verify the 1–17 proposal against its preserved baseline
python3 tools/package_editorial_review.py --check # check the packaged proposal
python3 -m unittest discover -s tests -v
```

The shared TTS converter has known word-corruption defects; scripts are not recordings and need correction and listening before use. Neither a proposal nor a research assertion becomes approved merely by appearing in a build.
