# manuscript/

**One canonical Markdown file per chapter** (Style Guide §6.1). Nothing else lives here — no outlines,
no notes, no "chapter 2 draft FINAL v3".

**Current drafts:** `09-the-term-1879.md` runs from the April 18 departure through the trial and
Caleb's April 26 request. `10-the-empty-year.md` continues at the mill gate and runs through the
November 11 boundary encounter. `11-margarets-book.md` ends with Caleb's hand extended for Matthew's
letter; `12-the-name.md` ends November 13 as Caleb summons three companions and Joshua takes up his
bridle. `13-johnson-city.md` continues that ending through the encounter with Matthew and the return
to Harper's gate on November 17. `14-the-burning.md` continues at the barn; `15-the-missing-page.md`
carries the examination into January; `16-first-blood.md` follows the road shooting; and
`17-the-letters.md` reaches December 11, 1880. **Chapters 9–13 have been reviewed and primarily
approved by the author**. Chapters 14–17 have received editorial continuity and quality checks but
await author review; see `docs/act-2-draft-review.md`. Historical and legal checks remain open. The
compiler includes every numbered chapter, currently 1–17.

Chapter 1's newer Drive opening and Chapter 8's land-only notice are reconciled into Git. The separate
Drive working compilation still includes only Chapters 1–12 and labels Chapters 9–12 reviewed and
primarily approved; the [Chapter 13 working Doc](https://docs.google.com/document/d/1eZrxXsd2BP4OJUdMQy_BKxWZT8p6TLuHStYmPCnTt1o/edit)
is separate and carries the same qualified status. The earlier eight-chapter compilation remains a reference.
Chapters 14–17 are separate [Drive review drafts](../docs/drive-sync-status.md#manuscript-and-review-files),
not additions to the older compilation or Chapter 13 Doc. `tools/stage_review.py` builds a scoped
1–12 review from source and stages the separate Chapter 13; `--through 13` creates a differently
named, labeled 1–13 review build locally, and `--through 17` creates a 1–17 build plus separate
chapter files that label 14–17 as awaiting author review.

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
questions; see the Chapters 14–17 checkpoint in the period audit.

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
are recorded in Git; Chapters 3, 4, 6, and 7 still need later separate legal-language passes. All nine
reconciled working Docs were created as separate copies; compare Drive before any future update.

## Naming

```
01-the-measured-hollow.md
02-the-second-chain.md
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
