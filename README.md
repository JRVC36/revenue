# REVENUE

**A novel. Western North Carolina, 1878–1881.** The whiskey tax at ninety cents on the proof gallon, and
the law that takes the land underneath the still. A railroad is coming the whole time and never shows up.

Status: **All 28 main-story chapters are drafted and a local editorial revision is ready for review.** Prior versions of Chapters 9–13 received qualified primary approval; other revisions remain under review except for specific decisions in the revision log. Chapters 14–28 await broader author review. The three-document epilogue is drafted locally for author review, and important historical and legal research remains open. The [revision log](docs/editorial-revisions.md) records the changes and their overlap with—but not wholesale adoption of—the [frozen 1–17 proposal](editorial-review/README.md). The earlier draft is [preserved](snapshots/pre-editorial-revisions/README.md). Drive snapshots predate this local revision; see [sync status](docs/drive-sync-status.md).

## Start here

- **Read the revised Chapters 1–28:** [browser copy](deliverables/REVENUE-full-manuscript.html) · [Markdown](deliverables/REVENUE-full-manuscript.md). The [earlier Google Doc](https://docs.google.com/document/d/1137eja4V9hT0xZzPArpA74Buexx8amAp8nlW3zke548/edit) does not include this local revision.
- **Find a chapter or document:** [chapter index](manuscript/README.md#chapter-index) · [project index](docs/project-index.md) · [Drive Start Here](https://docs.google.com/document/d/1hJipzxkbnWDz7w9uF1cNUiF16FrHRm8U43eGgrZk-KY/edit).
- **Read Act Three only:** [browser copy](deliverables/REVENUE-act-three.html) · [Markdown](deliverables/REVENUE-act-three.md) · [chapter checks](docs/act-3-draft-review.md).
- **Review changes:** [revision log](docs/editorial-revisions.md) · [exact diff](docs/editorial-revisions.patch) · [earlier draft](snapshots/pre-editorial-revisions/README.md) · [frozen 1–17 proposal](editorial-review/README.md).

Reading copies are snapshots, not a two-way sync. At the earlier export, the native Google Doc's chapter bodies, paragraph and scene breaks, and italics matched the **pre-revision** sources. Later Drive edits, comments, suggestions, and visual pagination were not checked. Compare those before replacing or merging any Drive document.

---

## What this repository is for

`REVENUE` is one of the book projects under `Drive/Books/`. The house rule (Style Guide §6.1) is that a
book is **self-contained in Git with zero external dependencies** — the repo is the source of truth and
Google Drive is where a *build* gets shared. The Drive copy of the outline is preserved verbatim at
`docs/outline-v1-verbatim.md` and is never edited; every change to the story happens in `canon/`.

## Structure

```
canon/
  canon-v1.md                     SOURCE OF TRUTH: rulings, timeline, cast, legal mechanics,
                                  voice rules, the blocked-question list, continuity anchors
docs/
  act-1-beat-sheet.md             detailed scene-by-scene blueprint for Act One (Chapters 1–8)
  act-2-beat-sheet.md             author-approved outline and research gates for Act Two (Chapters 9–17)
  act-2-draft-review.md           chapter-by-chapter editorial checks and open gates (Chs. 14–17)
  act-3-draft-review.md           per-chapter quality/continuity checks and open gates (Chs. 18–28)
  act-1-style-audit.md            prose-level historical-fiction style audit & change logs (Chs. 1–8)
  author-style-guide.md           standing craft rules (verbatim from Drive; repo copy wins)
  outline-v1-verbatim.md          the outline as written in Drive, unaltered, with line numbers
  research-gaps-and-questions.md  the research asks handed back to the author (21 asks, 23 questions)
  period-audit.md                 verification ledger: every year, law, and object the book prints
  pitch-and-blurb.md              one line, paragraph, genre promise, blurb
  beta-reader-note.md             the one-page questionnaire sent with partials
  query-letter.md                 original query draft (not submission-ready)
  revision-drafts/                separate query, lean Chapter 1, and author-review notes
  statesville-land-claim-research.md   provisional Chapter 9 research checkpoint
  project-index.md                task-oriented map of current, proposed, and historical material
  drive-start-here.md             local counterpart of the Drive landing guide
  drive-sync-status.md            Drive locations, verification limits, and sync precautions
  drive-snapshots/                preserved references from earlier native Drive Docs
  six-phase-editorial-report.md   historical eight-chapter evaluation
  editorial-revisions.md          current pass, review boundaries, and remaining research
  editorial-revisions.patch       exact changes relative to preserved chapter sources
  bibles/
    character-bible.md            who wants what, what they will not say, and how each of them talks
    historical-context-bible.md   the 1878–82 revenue war, the court, the railroad, what is invented
    vocabulary-tone-bible.md      the words, the bans, AND the linter's rule table (§7)
    related-documents-bible.md    what exists where, and the archive list still owed
manuscript/
  NN-chapter-slug.md              one file per chapter (see manuscript/README.md)
deliverables/
  README.md                       guide to generated snapshots
  REVENUE-full-manuscript.*       browser and Markdown reading copies, Chapters 1–28
  REVENUE-act-three.*             browser and Markdown reading copies, Chapters 18–28
  REVENUE-editorial-proposal-1-17.zip  separate, unapproved proposal snapshot
editorial-review/                 frozen 1–17 proposal, not adopted wholesale
snapshots/pre-editorial-revisions/  28 original chapters and four earlier reading copies
tools/
  check.py                        anachronism + continuity linter, built FROM the vocabulary bible
  readability.py                  narration-only sentence and syllable diagnostics
  build_full_manuscript.py        deterministic local 1–28 reading copies; no Drive upload
  build_act_three.py              deterministic local Act Three reading copies; no Drive upload
  verify_google_doc_export.py     compare DOCX/text exports with chosen 1–28 sources
  verify_frozen_proposal.py       verify preserved snapshot and original proposal, read-only
  package_editorial_review.py     package or verify the separate proposal ZIP
  compile.py                      dist/revenue.md · dist/revenue.html · dist/revenue-audiobook.txt
  drive_stage.py                  dist/drive/{chapters,docs}/*.html staged for Google Docs sync
  stage_review.py                 scope and label review builds; stage standalone Chapter 13
  drive-manifest.json             Google Drive folder & Doc IDs mirrored under Drive/Books/Revenue
  sample/                         the fixture the tools are tested against (deliberately dirty)
tests/                            standard-library regression checks for production tools
dist/                             generated builds — gitignored; selected copies are shared on Drive
google_drive/                     raw Drive exports — gitignored, not editable
```

## Commands

```bash
python3 tools/check.py                      # lint manuscript/ — a BAN exits 1 and blocks all builds
python3 tools/check.py --stats              # Pass-4 audit: the tic count, dash and filter budgets
python3 tools/check.py --all                # sweep the outline and the gap list too (bibles excluded)
python3 tools/readability.py                # per-chapter rhythm report (dialogue is not scored)
python3 tools/build_full_manuscript.py       # local browser and Markdown copies, Chs. 1–28
python3 tools/build_full_manuscript.py --check # verify copies against sources, read-only
python3 tools/build_act_three.py             # local browser and Markdown reading copies, Chs. 18–28
python3 tools/build_act_three.py --check     # verify reading copies against current source, read-only
python3 tools/verify_google_doc_export.py path/to/export.docx --text path/to/export.txt # compare with current sources
python3 tools/verify_google_doc_export.py path/to/export.docx --source snapshots/pre-editorial-revisions/manuscript # compare earlier snapshot
python3 tools/verify_frozen_proposal.py      # verify the proposal against its preserved baseline
python3 tools/package_editorial_review.py --check # verify the proposal ZIP
python3 tools/compile.py --only md          # all chapters; import build contains page-break markers
python3 tools/compile.py --only html        # all chapters; Docs import requires follow-up formatting
python3 tools/drive_stage.py                # stage individual chapters & docs HTML for Drive sync
python3 tools/stage_review.py               # stage 1–12 review and separate Chapter 13
python3 tools/stage_review.py --through 13  # optional distinct 1–13 review and TTS
python3 tools/stage_review.py --through 17  # distinct 1–17 build and separate pending chapters
python3 -m unittest discover -s tests -v    # production-tool regression tests
python3 tools/compile.py --src tools/sample --out /tmp/dist   # dry run against the fixture
```

No third-party packages, Python 3.9 standard library only. **Git is the working source** (`canon/`,
`docs/`, and `manuscript/`). Drive is a sharing and review workspace that may also contain newer edits:
compare before mirroring, and do not replace a native Doc wholesale merely because it has the same name.
Google Docs uploads of the compiled HTML require a document-wide Georgia font pass and conversion of the
`[[PAGE_BREAK]]` markers into real page breaks in reverse index order. The shared compiler's TTS conversion
has known corruption of ordinary `am`/`ma’am`, some dialogue `No.` and interruptions; do not treat its output
as production-ready. The separate 1–17 proposal has its own guarded TTS build, which still needs listening.

### Current Drive workspace

- The [Drive Start Here guide](https://docs.google.com/document/d/1hJipzxkbnWDz7w9uF1cNUiF16FrHRm8U43eGgrZk-KY/edit) and six numbered folders separate the current 1–28 reading snapshots, individual Chapters 1–12, Chapters 13–17 and author review, research, original source material, and earlier compilations and scripts.
- The [1–28 Google Doc](https://docs.google.com/document/d/1137eja4V9hT0xZzPArpA74Buexx8amAp8nlW3zke548/edit), [downloadable HTML](https://drive.google.com/file/d/1MNScMWV_Iq5gZYZ1WcgJ_0I29XjvR9XS/view), and Act Three checks are separate **pre-revision** snapshots, not mirrors of this local pass. Chapters 18–28 are present in the combined copy, not as individual Drive chapter Docs.
- [Chapters 14–17](docs/drive-sync-status.md#manuscript-and-review-files) also have separate pending-review Drive Docs. The [frozen 1–17 proposal folder](https://drive.google.com/drive/folders/11riOP7VUs7knUb6xi3Rml9JVgK8aMzVY) was not adopted wholesale; [44 changes initially overlapped](docs/editorial-revisions.md) the local pass; E42 was later reversed at the author's direction.
- Earlier 1–8 and 1–12 compilations, TTS scripts, and reconciled working Docs remain available with their existing IDs; they may be older than the repository. None of the existing document bodies or TTS files was overwritten during the reorganization.
- There is **no automatic two-way sync**. Compare each Drive revision, suggestions, and comments with Git before incorporating edits or replacing a Doc. At the earlier export, the native 1–28 Doc's chapter text, paragraph and scene breaks, and italics matched the pre-revision sources; visual layout and later changes were not checked. See [Drive status](docs/drive-sync-status.md) and the [manifest](tools/drive-manifest.json). TTS files are text, not verified recordings.
- The local pass revised legal wording in Chapters 3, 4, 6, and 7, including the R-22 collector route. Local filing, sentencing, ledger custody, the March re-taking, property claims, and related mechanisms still require research.

## The rulings that govern everything

Recorded in `canon/canon-v1.md` §1 and re-derived nowhere else. Summarized here only so a new reader
knows what shape the book is in:

1. **R-1 — It is a novel.** The outline's stage idiom is *translated*, not honored: settings become
   weather and labor, exits become bodies, the cast list's ages become debts and calluses.
2. **R-2 — The railroad is in the book as approach.** Grading powder, a federal transit, men who walk out
   for the grade. **No rails and no train before mid-1882** — and, per R-5, none at all.
3. **R-3 — The engine is forfeiture of the land, not the 90 cents.** The triable question is *did the
   neighbor know and permit*, not *does the distiller owe*. That makes the barn fire a crime against the
   government's own interest, makes the missing written order the eloquent page, and gives Margaret
   standing in her own right.
4. **R-4 — Joshua is the spine (~80%), Margaret the secondary (~20%).** Two heads in the whole book;
   Parrish is never inside, so his turn has to be legible in what he writes and what he leaves out.
5. **R-5 — The book ends in autumn 1881 and the train is never seen.** The final sound is powder off the
   far side of a ridge, or a report of a date; a whistle would be an anachronism (Hampton, 15.5 air miles
   behind Doe River Gorge, was the rail head in October–November 1881) and a picture would be a symbol, and
   both are refused on purpose.
6. **R-6 — Joshua is the elder brother and the owner in fee.** He inherited the farm and mortgaged it, so
   Parrish threatens his adjoining deed as well as his brother's wife's land. Ownership alone does not
   establish knowledge or forfeiture of Joshua's whole property. Jacob 45, Joshua 50.
7. **R-7 — Margaret owns the forty acres the still stands on**, as a married woman's separate estate under
   the 1868 constitution. That is why Jacob put the still there — it is the only ground his creditors cannot
   reach — and why the trial is about her knowledge rather than his debt. It also corrected R-6: the barn is
   on her freehold, adjoining Joshua's mortgaged farm, and the government's second move is to argue that
   those two places are one place.
8. **R-8 — Caleb is Joshua's firstborn**, given to Jacob's house in 1862 when Joshua enlisted and the boy's
   mother died. The informer and the man who comes for him were raised as brothers; nobody in the book says
   any of it, and three planted facts (`canon §10`, the "Caleb audit") carry the whole arrangement without a
   single statement.
9. **R-9 — What Parrish pays is an audit of himself.** The Department asks him why a barn the United States
   had a claim on was burned; both honest answers end him, he writes the second one in his fair hand, and the
   complaint closes without adverse finding. Because R-4 keeps us out of his head, his whole cost is carried
   in paperwork — and the last thing he does in the book is shut a file.
10. **R-10 — Matthew asks for three things: the store debt, the day of the raid, a written appointment.**
    Granted, granted, refused — and the day he picked gets a fifteen-year-old shot behind Harper's barn, which
    is the first of this book's two deaths and the reason the cove's later restraint is restraint. He is "paid"
    by a Treasury order returned uncashed, marked *person unknown*.
11. **R-11 — Hoss Tyler is a creditor, not a Judas, and Harper is the man who said *don't*.** The day book
    is produced, not bought, under the R-22 collector-channel story route. Tyler's protest remains an object;
    its evidentiary effect is unverified. The barn burned in Act Two belongs to the one neighbor who was right
    in Act One. Being right is not a defense in this book, only a forecast.
12. **R-12 — The book ends in typography.** Three documents after the last human scene: the agent's 1882
    report (with the boy's name spelled right), a county history with the year wrong by two, and the title page
    of a dime novel about Caleb. No author's note, no apology for accuracy — the verification record stays in
    this repo, where it does its work.
13. **R-13 — The court and its scheduled terms are real; the story's sittings are fictional.** The federal
    circuit and district courts were scheduled at **Statesville** on the third Mondays in April and October.
    The actual 1879 sitting and premises remain unverified. In the story Jacob is convicted **21 April 1879**
    and released **21 April 1881**; Caleb is tried **17 October 1881**. Those dates and the two-year sentence
    are story choices, not proof of sentencing or release practice. Judge Robert Paine Dick is named in the
    docket and never given an invented word or act. The ruling rebuilt the chapter map as v1 (**28 chapters**)
    and moved *The Return* ahead of *The Surrender*.
14. **R-14 — "The Whistlers" is the enemy's word.** The name is kept as owned invention and appears only in
    print *about* the cove — the Bureau's papers, the county paper, the dime novel that ends the book — because
    naming the meeting is the evidence the hollow has spent the whole book not having. It also shares a word
    with the sound the book refuses to describe (R-5), and the overlap is never explained. "The Regulators" was
    rejected: it imports 1768–71 and reads as a borrowed thesis.
15. **R-15 — Above Cranberry Forge and Elk Park: Mitchell County on the docket, Burke and Watauga in the deed
    box.** In 1878–1881 Cranberry and Elk Park sit in **`Cranberry Township, Mitchell County`** (seat
    **Bakersville**; formed 16 Feb 1861), *not* Burke — though that same ground was Burke before 1833 and
    Watauga 1849–61, and both older courthouses (Morganton 1865, Boone 1873) burned before Act One opens, making
    Margaret's folded deeds the only copies left. Putting the hollow at the railroad's exact destination also
    makes the 1880–81 blasting across State Line Gap genuinely audible while Doe River Gorge still blocks any
    whistle from Hampton. `Newland` (1911–12) joins `Avery County` (1911) on the `BAN` list.
16. **R-16 — 1861–1876 is bone structure, never a speech.** Joshua walked over State Line Gap into the Union
    army in summer **1862** (the same summer Congress enacted the July 1, 1862 distilled-spirits tax to pay his
    army) and mustered out at **Knoxville in 1865** (unit kept unnamed on the page), so the government coming
    for his deed is his own side; Jacob stayed on the mountain 1862–65 dodging Home Guard sweeps and raising
    Caleb (locking R-8); and the **1868 NC Constitution** sits in the room solely as paperwork — both the
    feared township tax-sale regime and the `Art. X §6` clause that shields Margaret's forty acres (R-7). No
    Klan subplot, no party speeches.
17. **R-17 — `Blockader` on the mountain, `moonshiner` in outside print only (closes §9 Q-1…Q-14).** Around
    their own tub the Brennans use work-verbs (*making*, *running*, *a run*, *the whiskey*); when mountain or
    county-town speakers name the trade as a class, the word is **`blockader` / `blockading` / `blockade
    whiskey`** (wartime blockade carryover, never explained); Parrish speaks the statute (*illicit distiller*);
    and **`moonshiner` / `moonshine` belong strictly to outside print** (newspapers, *E2*, *E3*), never to
    narration or dialogue.
18. **R-18 — *The Missing Page* (Ch. 15): Parrish puts a connected-premises claim to Joshua over
    Tyler's day-book exhibit, and Joshua spots Matthew's omitted folio.** After Harper's barn burns (Ch. 14) —
    with Jacob already serving his two years from the April 1879 Statesville term (R-13) — Parrish turns the
    civil *in rem* libel onto Joshua's mortgaged farm (`Parcel A`: mill, water race, cart road) as *"premises
    connected therewith"* and examines Joshua over a clerk's certified exhibit schedule copied from Hoss
    Tyler's seized day book (R-11). While answering carefully enough not to hand Parrish a forfeiture
    admission, Joshua — who knows Tyler's foliation from fifteen years of settling mill-toll balances — sees
    the skipped folio number where Matthew's settled store account (`"by order of the agent"`, R-10) was left
    out of the public exhibit copy. The omission alone does not prove fraud; admissibility and the reach of
    the claim remain open. *Stowell* is an 1890 comparator, not a case the characters can cite. Neither man
    speaks Matthew's name.
19. **R-19 — *The Deposition* (Ch. 23) & *The Burning* (Ch. 14): Parrish's hired possemen lit Harper's barn
    without orders, and Margaret trades her double-edged fire affidavit for `Elisha Councill`'s name in *E1*.**
    Reconciles Ch. 14 with R-9 and the outline: Caleb's network stores whiskey under William Harper's barn
    floor over his Act One *don't* (R-11), and Parrish's hired raid party staves in the kegs and fires the barn
    without Parrish's order. In *The Deposition* (Ch. 23), Margaret requires Parrish to strike `"a boy"` and
    write **`Elisha Councill`** in his Commissioner's report (*E1*, R-10/R-12), then swears one strictly true
    sentence about what she witnessed — Parrish gave no fire-setting order within her hearing and called his
    men back as fire caught beside the kegs and whiskey ran. She cannot testify to a private order she did not
    hear (R-21); the planned 1882 Bureau outcome belongs to the unwritten epilogue.
20. **R-20 — *Did She Know?* (Ch. 26): Margaret presents her deed and answers narrowly.** The current
    provisional draft does not establish that her copy is the only one or that a limited record search proves
    no examination exists anywhere. Bell raises state-law arguments; the *Scott v. Battle* decision's date and
    availability remain open, and neither state case settles federal forfeiture. The government offers her
    Harper statement, Bell objects, and no admission ruling or final land result is shown. Joshua later weighs
    alternatives and chooses to sell; foreclosure is not automatic. The intended *E1* remains unwritten.

21. **R-21 — Act Two's chronology and written disclosure are accepted.** In November 1879 Joshua writes
    Matthew's name for Caleb but does not identify him aloud as the informer until Chapter 24. The Johnson
    City beating precedes Harper's **17 November 1879** fire; the deputy dies **22 January 1880**, and Joshua
    does not see who fired. Chapter 17 hands directly into Chapter 18 on **11 December 1880**; Jacob returns
    after his **21 April 1881** release and before the later ambush. These are fictional story dates, not
    verified history; legal, prison, medical, and mortgage research remains open.
22. **R-22 — January books through the collector.** Parrish applies to the proper collector and Tyler
    produces the books in response to a collector-channel summons. A ten-day interval is a story detail,
    not a statutory period; custody, the protest's evidentiary effect, and the March re-impoundment remain
    open. The Chapter 3, 6, and 7 prose has not yet been revised to implement this ruling.

## Editing workflow

Draft in `manuscript/`, run `check.py`, then update `canon/canon-v1.md` in the same commit if the scene
that works on the page disagrees with a bible. When the canon and a bible conflict, **the canon wins**.
When a bible's rule is a linter rule, edit the bible (`docs/bibles/vocabulary-tone-bible.md` §7) — the
linter reads its own rules from there, so the check and the prose never drift apart.

`OPEN` questions are listed in `canon/canon-v1.md` §9 and are being answered **one at a time by the
author**, in that order; each answer becomes a numbered ruling in §1 with the tag `AUTHOR`.
