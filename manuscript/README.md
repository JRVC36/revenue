# manuscript/

**One canonical Markdown file per chapter** (Style Guide §6.1). Nothing else lives here — no outlines,
no notes, no "chapter 2 draft FINAL v3".

## Chapter index

The links below open the editable Git source. For a continuous read, use the [full browser copy](../deliverables/REVENUE-full-manuscript.html) or [Markdown copy](../deliverables/REVENUE-full-manuscript.md).

### Act One: The Threshold

- [01 — The Water Is Right](01-the-water-is-right.md)
- [02 — Powder on the Ridge](02-powder-on-the-ridge.md)
- [03 — The Office](03-the-office.md)
- [04 — What a No Costs](04-what-a-no-costs.md)
- [05 — Keep Making It](05-keep-making-it.md)
- [06 — Gauger’s Work](06-gaugers-work.md)
- [07 — The Store Debt](07-the-store-debt.md)
- [08 — The Cold Still](08-the-cold-still.md)
### Act Two: The Weight of It

- [09 — The Term, 1879](09-the-term-1879.md)
- [10 — The Empty Year](10-the-empty-year.md)
- [11 — Margaret’s Book](11-margarets-book.md)
- [12 — The Name](12-the-name.md)
- [13 — Johnson City](13-johnson-city.md)
- [14 — The Burning](14-the-burning.md)
- [15 — The Missing Page](15-the-missing-page.md)
- [16 — First Blood](16-first-blood.md)
- [17 — The Letters](17-the-letters.md)
### Act Three: The Reckoning

- [18 — “We End It.”](18-we-end-it.md)
- [19 — The Warning](19-the-warning.md)
- [20 — The Return](20-the-return.md)
- [21 — The Ambush](21-the-ambush.md)
- [22 — The Search](22-the-search.md)
- [23 — The Deposition](23-the-deposition.md)
- [24 — The Surrender](24-the-surrender.md)
- [25 — The Term, 1881](25-the-term-1881.md)
- [26 — Did She Know?](26-did-she-know.md)
- [27 — The Mill Sold](27-the-mill-sold.md)
- [28 — The Far Side of the Ridge](28-the-far-side-of-the-ridge.md)

**Current drafts:** `09-the-term-1879.md` runs from the April 18 departure through the trial and
Caleb's April 26 request. `10-the-empty-year.md` continues at the mill gate and runs through the
November 11 boundary encounter. `11-margarets-book.md` ends with Caleb's hand extended for Matthew's
letter; `12-the-name.md` ends November 13 as Caleb summons three companions and Joshua takes up his
bridle. `13-johnson-city.md` continues that ending through the encounter with Matthew and the return
to Harper's gate on November 17. `14-the-burning.md` continues at the barn; `15-the-missing-page.md`
carries the examination into January; `16-first-blood.md` follows the road shooting; and
`17-the-letters.md` reaches December 11, 1880. `18-we-end-it.md` begins at that handoff, and
Chapters 19–28 continue through the November 1881 ending. **Prior versions of Chapters 9–13 received
qualified primary approval.** Other local revisions remain under review except for specific author
decisions in the revision log. Chapters 14–28 await broader author review; see `docs/editorial-revisions.md`, `docs/act-2-draft-review.md`
and `docs/act-3-draft-review.md`.
The three documentary epilogue pieces are drafted in [epilogue.md](epilogue.md) and included in the full reading copy. They await author review; historical and legal checks
remain open. The shared compiler includes every numbered chapter, currently 1–28; its TTS output has
known conversion defects and is not production-ready.

Chapter 1's newer Drive opening and Chapter 8's land-only notice are reconciled into Git. The separate
Drive working compilation still includes only Chapters 1–12 and labels Chapters 9–12 reviewed and
primarily approved; the [Chapter 13 working Doc](https://docs.google.com/document/d/1eZrxXsd2BP4OJUdMQy_BKxWZT8p6TLuHStYmPCnTt1o/edit)
is separate and carries the same qualified status. Chapters 14–17 are separate [Drive review drafts](../docs/drive-sync-status.md#manuscript-and-review-files).
A new [1–28 working Google Doc](https://docs.google.com/document/d/1137eja4V9hT0xZzPArpA74Buexx8amAp8nlW3zke548/edit)
and [local browser copy](../deliverables/REVENUE-full-manuscript.html) both cover all 28 chapters, but
**the Drive Doc predates this local revision**. Chapters 18–28 are included in that combined Doc, not in
separate individual Drive Docs. At the earlier export, its chapter text, paragraph and scene breaks, and
italics matched the preserved pre-revision sources; comments, suggestions, later edits and visual pagination
were not checked.

`tools/stage_review.py` builds a scoped 1–12 review and stages Chapter 13; `--through 13` or
`--through 17` builds different local review scopes. `tools/build_full_manuscript.py` and
`tools/build_act_three.py` build the complete and Act Three local reading copies. None uploads or merges
Drive edits. The frozen 1–17 editorial proposal was not approved wholesale; 44 changes initially overlapped
the local pass; five now have further adaptations and E42 was reversed at the author's direction. The
toll passage was separately rephrased. See
`docs/editorial-revisions.md`.

The six-bushel meal transactions at forty cents per bushel are fictional quotations, not verified market
prices. The Chapter 9 travel-money piles are the characters' estimates, not verified lodging or feed
rates; those costs still need research. Chapter 10's partial interest payment follows the approved story
arithmetic; it does not establish a foreclosure, a new lien, or historical terms for this fictional deed
of trust. Chapter 11 invents Margaret's $1.15 share of travel spending and the 35¢ she brought home;
these are story accounting, not verified lodging or feed prices. The authority for the boundary
measurement remains unverified; the surveyor requests Margaret's cooperation without claiming a legal right.
Chapter 12's rumors, Burleson confrontation, Johnson City stable and wheelwright, and travel particulars are
fictional; no historical employer or exact 1879 business location has been verified. Chapter 13's board
yard, doctor, fee, route stops, and food costs are likewise inventions. Period sources and their limits
are documented in the Chapter 13 section of `docs/period-audit.md`; local medical practice is unverified.
Chapters 14–17 introduce a fictional barn search and fire, selected records and examination, a deputy's
death, questioning, partial interest payment, and prison correspondence. Their legal forms, authority,
medical and fire mechanics, mortgage terms, correspondence, and local procedures remain open research
questions; see the Chapters 14–17 checkpoint in the period audit. Chapters 18–28 add fictional travel,
a wound and inquiry, court and custody scenes, and a private sale while a government claim remains
unresolved. Their prices and legal, medical, and recording mechanics are not verified. The October
1881 *Scott v. Battle* decision date and circulation are a specific open issue; see the Act Three
review and period audit before treating the hearing's argument as historically settled.

The land scene stages Margaret leaving a written statement with a clerk; the draft has **not established
a completed filing or receipt**. The author permits inventing the small detail of the land-claim filing.
That permission is fiction, not verification of the 1879 W.D.N.C. form, sequence, oath, fees, independent
security, or court premises. A claim does not guarantee that her land is safe. The author ruled that the
former $250/two-freeholder demand does not attach to her land claim; any eligible §3460 goods claim is
separate. The trial testimony, two-year sentence and fine, and courtroom logistics are fictional; the
criminal-sentencing, sale, and ledger-evidence gates remain open. The draft does not stage an apparatus
sale. The [Early Office Museum](https://www.officemuseum.com/Pens.htm) reports an 1869 purchase of blotting paper; the clerk's
particular equipment is fictional. For the evidence and optional archival inquiry, see the
[provisional Statesville research checkpoint](../docs/statesville-land-claim-research.md).
See the [sync status](../docs/drive-sync-status.md) before any Drive update. R-22 and Gate 1/2 research
are recorded in Git; a local pass revised the legal language in Chapters 3, 4, 6, and 7, but the
underlying historical questions remain open. All nine reconciled working Docs were created as separate
copies; compare Drive before any future update.

## Naming

```
01-the-water-is-right.md
02-powder-on-the-ridge.md
10-the-empty-year.md
```

- `NN` is the book's running order and the chapter number. `compile.py` numbers the chapter from the
  filename, so the file `07-….md` **is** Chapter 7 whatever its heading says.
- The slug is the chapter's *object or hour*, not its theme (`07-the-loose-mules.md`, never
  `07-the-reckoning.md`). It becomes the Drive/Google Docs title if a chapter is ever exported.
- The heading inside is `## Chapter NN: Title Case Title`, and it must agree with the filename
  (`check.py` flags both directions of disagreement).
- An act opens with a first-level heading on the first line of the chapter that opens it:
  `# Act Two: The Weight of It`. One act heading per act, and **no two acts share a title** — the
  outline has "THE RECKONING" twice and the build will fail until that's resolved.

## Form rules inside a chapter file

| Thing | Do this | Because |
|---|---|---|
| Scene break | a bare `---` line on its own | `compile.py` renders it as a centered asterism `*   *   *`; a horizontal rule in the typeset build is the mark of a draft, not a book |
| Dialogue | `“Curly quotes,” he said.` | the linter's anachronism bans apply to **narration only**; character speech is exempt by design (§5.2) |
| Numbers | spelled out in prose — *ninety cents*, *two years*, *the eighteenth of October*; digits allowed only in a ledger, a notice, or a heading | the audiobook build must end with **zero digits** (§6.3) |
| Years | every printed year needs a row in `docs/period-audit.md` | §5.1: verify by exact year. `check.py` NOTEs every year so the ledger can't fall behind the draft |
| Dash | one em dash per paragraph maximum in dialogue; ~6 per 1,000 words of narration | the outline runs 14/1k. `check.py` counts |
| Interiority | only when the POV is alone | §2.3, hard law |
| The tic | `not X — it's Y` is at **two in the whole book** | §4 Pass 4 |

## Workflow

1. Draft in the repo file; compare Drive for intervening author edits before publishing or replacing any mirror.
2. `python3 tools/check.py manuscript` before ending a session; a `BAN` means stop and fix it now,
   because a banned word in chapter 3 is in twelve chapters by the time you notice.
3. `python3 tools/readability.py` when a chapter feels *smooth* — smooth is the failure mode here; the
   report tells you whether the chapter is bimodal or stuck in the dead middle.
4. When a scene works on the page and contradicts a bible, **the page wins** and you update
   `canon/canon-v1.md` in the same commit (the guide's precedence rule).
