> **Historical review snapshot:** This assessment covered eight chapters. Chapters 9–12 now exist as
> separate review drafts. Its word counts and change log describe that earlier review, not the current
> compiled manuscript. Research gates and uncorrected manuscript passages remain open.

# REVENUE — Six-Phase Editorial Evaluation

**Review date:** 2 November 2026 **Scope:** The current eight-chapter Act One draft, the Act Two blueprint, canon, period/research logs, and the existing Act One style audit. **Status:** Editorially promising partial manuscript; **not** a completed novel or query-ready package. The full plan is 28 chapters and 85,000–100,000 words; eight chapters are drafted. Per the standing one-beat-per-turn rule, the only manuscript beat revised in this turn is Chapter 1’s opening scene. Chapter 3, Chapter 6, and Chapter 7 legal-language corrections are flagged below, not silently changed.

## Executive diagnosis

*REVENUE* has a distinctive engine: ordinary material choices—water, corn, credit, land, and the handling of a book—become the machinery of a federal prosecution. Act One is strongest when the reader can see and price the work before anyone explains the law. The Chapter 1 rescue and drought decision, the parcel boundary, Tyler’s day books, and Margaret’s notice of seizure give that engine physical form.

The largest remaining risk is not sentence craft. It is the gap between the corrected legal research and several still-uncorrected manuscript statements. R-22 now selects a collector-channel summons as the fictional January story route, but Chapters 3, 6, and 7 still contain direct-agent or “statutory ten-day” language. These need later, single-beat manuscript passes. Keep the author-selected story mechanism clearly separate from what the sources establish about 1879 law or W.D.N.C. practice.

### Current count and diagnostics

- tools/compile.py: **32,015** words in the eight chapter bodies.

- tools/readability.py: **24,032 narration words**, median sentence 11.75 words, 1.39 syllables per word.

- tools/check.py --stats: **24,078 plain-text words**, 0 BAN, 0 FLAG, 5 NOTE; 8 em dashes (0.3/1,000 words), 0 filter words, and 0 instances of the “not X — it’s Y” tic.

- These counts use different project tools and are intentionally labeled rather than collapsed into one number. The audiobook build is regenerated with no raw digits.

## Phase 1 — Market position and opening assessment

### Positioning

The clearest shelf promise is **literary historical fiction with a legal-procedural center**, set in western North Carolina in 1878–1881. The appeal is the material life and the way paperwork turns neighborly choices into legal exposure—not a feud saga, a shoot-out, or a romanticized moonshine adventure. The existing references to Horace Kephart and *Cold Mountain* are useful factual or tonal lineage, not a validated current-sales-comp set. Before querying, identify and verify two or three recent comps with comparable scale or procedural/property stakes.

The one-word title *REVENUE* fits the institutional theme, though it is broad and may be difficult to distinguish in search. Keep it as the working title; test alternatives only after the full draft gives the title’s final meaning.

### Opening

The revised opening scene is an effective literary-historical entrance: a wet plank cracks; a mule and its load teeter over the race ditch; Joshua, Caleb, and Matthew act before the scene asks the reader to absorb the novel’s legal machinery. The relationships are grounded in the first movement, the corn load is translated into physical weight, and Matthew’s twelve-dollar debt is tied to his half-share of the mule. The scene remains a pure “world before” sequence: no government rumor or premature case summary. Its strongest promise is that the novel will make economic and legal stakes legible through work.

The opening’s only watchpoint is number density across the chapter as a whole. Preserve the tactile rescue, but ensure the later bushel, toll, freight, tax, and mortgage figures each change a choice rather than repeat the same arithmetic for emphasis.

### Revised working logline

> *In 1878 western North Carolina, a miller sends water across a boundary to save his brother’s still; when the federal case follows that water toward the land, a married woman’s deed and a missing ledger page become the papers her family must rely on in court.*

## Phase 2 — Structural and character diagnostics

### Act One shape

The eight drafted chapters form a coherent escalation:

1.  Joshua refuses and then chooses to send drought water across a boundary, physically linking his mill work to Jacob’s still.

2.  The railroad survey provides a second, longer horizon: steel chain, grade work, powder, and wages approach without a train appearing on the page.

3.  Parrish gives the federal case a face and a clock.

4.  Joshua’s refusal to inform is priced against his mortgage and the cash work he needs.

5.  The cove’s meeting tests its discipline; Harper’s “don’t” is the control voice the community rejects.

6.  Tyler’s books and protest turn private accounts into potential public evidence.

7.  Matthew’s debt and the scheduled run converge with the raid; the single shot changes the story’s scale.

8.  Margaret’s first POV makes household inventory, title, and the seizure notice immediate rather than abstract.

That sequence moves from a domestic/economic decision to a federal case without losing the physical anchor. The approved Act Two blueprint extends the consequences—conviction, debt, the beating, Harper’s fire, the missing page, and the deputy’s death—but is still a blueprint, not finished prose. The first-act 7:1 Joshua/Margaret chapter split is consistent with the planned primary/secondary POV structure; track the balance by words across the full manuscript, not by forcing equal chapter counts.

### Character strengths

- **Joshua:** His moral compromise is strongest when shown as arithmetic and labor, not a stated thesis. He is a useful spine because he can read both the land and its records.

- **Margaret:** The separate-estate papers, kitchen inventory, and barn threshold give her a distinct way of knowing. Protect her from becoming only the legal-issue carrier; her household choices must continue to matter in her POV chapters.

- **Jacob:** Practical competence and the consequence of using another person’s land keep him from becoming a symbol of “the still.”

- **Caleb:** Tactical attention and loyalty are effective; preserve the R-8 prohibition against explicit or bodily-resemblance hints about his parentage.

- **Matthew:** His three asks and the ledger objects give him agency without breaking the no-interiority rule. Do not over-explain his motive after the actions already tell it.

- **Parrish:** Courteous procedural pressure is more compelling than villainy. Keep real officials’ acts on paper only, as canon requires.

- **Harper and Lish:** Harper’s warning is a clean moral counterweight; Lish’s age and death should remain specific and human, not an escalation prop.

### Structural risks to monitor

1.  **Legal exposition can arrive in clusters.** Let a physical task, a document, or an irreversible choice carry the first beat; give only the law needed to understand the immediate consequence.

2.  **The railroad is a deliberately separate front.** Keep its stakes in wages, sightlines, powder, and the chain motif until its later payoff. The no-train rule is a feature, not a gap to fill.

3.  **The 28-chapter design is not yet tested in full prose.** Act Two’s approved beats need room for travel, trial procedure, household costs, and aftermath; do not use the outline’s word targets as a substitute for scene turns.

## Phase 3 — Historical-fiction, legal-mechanics, and exposition audit

### R-22: January 1879 book route

The author ruling is now explicit: Parrish applies to the proper collector; Tyler receives a collector-channel summons and produces the books. A dated receipt may preserve a ten-day interval in the story, but **ten days is not a statutory custody term**. This is a fictional route informed by the 1879 *Internal-Revenue Manual*, p. 8; it does not establish a W.D.N.C. form, temporary-custody authority, or an evidence rule. Tyler’s protest remains an accepted story event, but its legal effect on authentication or admissibility is open.

The enacted 15 August 1876 transfer clause placed the supervisors’ transfer/suspension powers with the Commissioner and their other §3163 powers and duties with district collectors—not revenue agents. The 1 March 1879 amendments changed §§3152, 3163, and 3173; they do not supply a general agent summons power. Keep the January story route, the March 4 re-impoundment, any §3173 return trigger, a U.S. Commissioner’s subpoena, copying/certification, and exact local practice as distinct questions.

**Required later manuscript corrections (not edited in this turn):**

- **Chapter 3:** Its agent-authority statement based on the 1876 Act needs correction, or it must be unmistakably framed as Parrish’s false claim rather than narrator-verified law.

- **Chapter 6:** The direct-agent §3163 explanation and “formal ten-day” statutory receipt must be replaced with the R-22 collector-channel route. A ten-day receipt may remain only as a fictional dated interval.

- **Chapter 7:** “Ten-day statutory receipt” is still inaccurate. The March 4 re-impoundment and Commissioner’s subpoena need a verified trigger or must be framed as unresolved fictional procedure.

- **Chapter 4:** Correct the Supreme Court reference: *United States v. Distillery*, 25 F. Cas. 854 (1873), is a circuit-court opinion whose judgment was reversed for a new trial, not a Supreme Court ruling.

- **Chapter 8:** Keep the seizure notice as the government’s land claim, not a final decision. The land claim remains separate from the goods process.

### Gate 1: land and goods are separate

The approved ruling keeps the §44 land proceeding distinct from §3460 goods process. A §3460 goods claim is available only for covered property appraised at \$500 or less; sale timing is conditional. Do not import the draft two-freeholder demand into §3460 or treat it as a settled land-claim requirement. The Chapter 8 notice concerns land only. The eventual land result remains contested until the story’s proceeding resolves it.

### Exposition rule

Do not make Folio 114’s omission alone proof of fraud. A missing folio is an observable clue and a reason for Joshua to challenge the transcript; the omission’s legal meaning still needs corroboration. Likewise, keep the protest as an object in the story, but do not call it self-authenticating evidence or imply that an author-selected paper route is proven federal procedure.

### Research trail

- [<u>Act of 15 August 1876, 19 Stat. 143</u>](https://www.govinfo.gov/content/pkg/STATUTE-19/pdf/STATUTE-19-Pg143.pdf): enacted transfer clause.

- [<u>1879</u> <u>*Internal-Revenue Manual*, p. 8</u>](https://books.google.com/books?id=WSMOAAAAYAAJ&pg=PA8): agent applies to the proper collector; it does not establish a ten-day receipt.

- [<u>Act of 1 March 1879, 20 Stat. 327</u>](https://www.govinfo.gov/content/pkg/STATUTE-20/pdf/STATUTE-20-Pg327.pdf) and [<u>related scan</u>](https://www.govinfo.gov/content/pkg/STATUTE-20/pdf/STATUTE-20-Pg327-2.pdf): amendments to §§3152, 3163, and 3173.

- [<u>*In re Meador*, 16 F. Cas. 1294</u>](https://www.courtlistener.com/opinion/8654660/in-re-meador/): supports seeking attachment after noncompliance; not unilateral agent removal or W.D.N.C. practice.

- [<u>*United States v. Certain Piece of Land*, 25 F. Cas. 366</u>](https://www.courtlistener.com/opinion/8658570/united-states-v-certain-piece-of-land/): contiguity/common ownership alone does not sweep in neighboring acreage.

- [<u>*United States v. Distillery*, 25 F. Cas. 854</u>](https://www.courtlistener.com/opinion/8658695/united-states-v-distillery/): limited ingress/egress discussion; reversed and remanded for a new trial.

- [<u>*Dobbins’ Distillery v. United States*, 96 U.S. 395</u>](https://supreme.justia.com/cases/federal/us/96/395/): seizure and in-rem procedure, not exact W.D.N.C. amendment practice.

- [<u>*Stowell*, 133 U.S. 1 (1890)</u>](https://supreme.justia.com/cases/federal/us/133/1/): later law, unavailable to an 1879 character.

## Phase 4 — Eleven-category prose audit

The detailed chapter-level edits remain in docs/act-1-style-audit.md; that file uses the project’s existing A–K shorthand where a change was logged. The following eleven descriptive lenses summarize the prose audit without pretending that every A–K code has a separate glossary entry.

| **Lens** | **Finding across Chapters 1–8** | **Direction to preserve** |
|----|----|----|
| 1\. Opening hook and scene promise | Strong physical opening; the revised rescue begins in action and earns the first economic stakes. | Keep concrete action before legal framing. |
| 2\. POV and psychic distance | The Joshua spine and Margaret’s limited secondary POV are disciplined; prior audit removed small mind-reading and future-omniscient leaks. | Interiority only in solitude; no other character’s private motive in a live scene. |
| 3\. Character voice and dialogue | Four-way register is distinct without eye dialect: family work-verbs, county/store speech, federal terminology, and the single “revenuer” beat. | Let cadence, trade nouns, and withholding carry voice; do not spell accents. |
| 4\. Syntax and grammatical logic | Prior audit corrected dangling modifiers, transferred epithets, compass logic, and strained inversions. | Prefer plain subject–verb–object under pressure; keep technical difficulty legible, not syntactically opaque. |
| 5\. Sentence rhythm | Bimodal rhythm is working: median sentence 11–12 words by chapter, with labor-periodic sentences against clipped crisis beats. | Preserve earned fragments and parallel ledger structures; do not flatten them into uniform prose. |
| 6\. Diction and period register | Physical and trade vocabulary is specific; specialist terms are most effective when the object is shown in use. | Plain visual English first; verify every printed year, object, rate, and law. |
| 7\. Repetition and motif control | Ledger, scale, debt, boundary, and water repetitions are structural; repeated freight math and word echoes were trimmed. | Keep motif recurrence; remove recap and accidental paragraph-starter echoes. |
| 8\. Modifiers and dialogue tags | The Act One audit cut most “quietly/evenly/flatly” tags and mechanical “flat/clean/square/neat” modifiers. | Reserve modifiers for literal material or a meaningful acoustic change. |
| 9\. Exposition and thematic explanation | The audit removed explanatory tails where objects already made the point; Chapter 5’s fourth retelling of corn freight math was cut. | Stop one sentence earlier; let papers, labor, and silence do the argument. |
| 10\. Physical blocking and economic grounding | Sightlines, loads, ledger surfaces, weights, measures, and work are generally staged with useful precision. | Keep first-touch measures attached to physical use; do not let a sightline or movement happen offstage. |
| 11\. Continuity, canon, and historical mechanics | The 112/224-pound error was corrected; Statesville distances reconcile from different starting points; legal-procedure gates are clearly logged. | Canon wins; keep parcel, injury, timeline, arithmetic, and R-22 distinctions in a single continuity ledger. |

### Quantitative read

The current corpus checker reports 0 BAN / 0 FLAG and 5 NOTE. The audit records 28 of 30 tone-policing tags cut; evenly falls to zero, quietly to two earned instances, and stock “not a muscle in his jaw/mouth moved” formulations to zero. The four modifier cluster has been substantially reduced, while material uses remain. These are diagnostics, not a mandate to replace every repeated word: the boundary, ledgers, and water need deliberate recurrence.

## Phase 5 — Continuity and style sheet

| **Anchor** | **Current rule / status** |
|----|----|
| POV and interiority | Third person limited, past tense; Joshua carries the spine, Margaret is the only secondary POV; no interiority with another person present. |
| Chapter 1 | Pure world-before sequence. Joshua’s drought decision to prop the trough across the boundary is the hinge; no government rumor. |
| Geography | Elk Cove and North Fork are invented; Cranberry Township, Mitchell County is the setting; Elk Park is an unincorporated clearing in this period. No shaded-cove alder stands. |
| Railroad | Approach only: survey, grade work, powder, wages. No train, rail, whistle, or engine on-page. |
| Legal chronology | 1876 §3163 transfer to Commissioner/collectors, not agents. R-22’s collector-channel summons is the selected January story mechanism, not verified local law. Ten days is a story interval, not statute. |
| Evidence | Tyler’s books and protest remain accepted story events. The protest’s authentication/admissibility effect, custody/return, certification, and March subpoena are open. Folio 114’s omission is a clue, not proof by itself. |
| Land and goods | §44 land proceeding distinct from §3460 goods process; ≤\$500 appraisal condition applies only to eligible goods; sale timing is conditional. No established two-freeholder demand. |
| Timeline | 1878–1881 story; Statesville spring term 21 Apr 1879 and autumn term 17 Oct 1881; Jacob’s two-year release date 21 Apr 1881. No train on-page at any date. |
| Numbers and objects | Anchor measures, weights, proof, and dollar amounts to physical use/labor on first touch. No glossary. Keep bushel, sack, proof, interest, wage, and road-distance math consistent across scenes. |
| Voice and style | No eye dialect. “Not X — it’s Y” tic ≤2 for the whole book. Plain visual English over jargon. Act One’s audit metrics are refreshed in the style audit and beat sheet. |
| Real people | Judge Dick and Collector Mott on paper only; do not invent their spoken acts. The killed deputy is not Burns. |
| One-beat constraint | Only Chapter 1’s opening scene was line-edited in this turn. Subsequent manuscript corrections must proceed one beat at a time. |

## Phase 6 — Executive synthesis, revised text, priorities, and checklist

### Priority sequence

**P0 — next manuscript beats (one at a time):**

1.  Chapter 6’s January summons/receipt passage: use R-22’s collector-channel story route; remove direct-agent §3163 power and “statutory ten-day” language.

2.  Chapter 3’s 1876 §3163 sentence: correct it, or make it plainly Parrish’s false assertion rather than the narrator’s legal fact.

3.  Chapter 7’s “ten-day statutory receipt,” March 4 re-impoundment, and Commissioner’s subpoena: separate the fictional story action from unverified statutory/local procedure.

4.  Chapter 4’s “Supreme Court” reference to *United States v. Distillery*: correct the court and disposition.

The recommended next single beat is Chapter 6’s January passage because R-22 now gives a clear story route; no new ruling is needed for that correction. Keep the March 4 subpoena as a separate research gate rather than treating it as solved by R-22.

**P1 — protect the story engine:**

- Keep the connection between water, land, debt, and paperwork causal and visible; do not turn the legal question into a lecture.

- Draft Act Two to the approved calendar, but let the scenes—not outline word targets—determine pacing. Give Margaret’s title and household work continuing agency.

- Keep the land notice as an allegation and the separate land claim unresolved until the proper story event.

**P2 — package and production:**

- Replace any pitch copy that claims Margaret automatically forfeits her land regardless of knowledge; the updated pitch keeps the claim contested.

- Add recent, verified comps before a query. The current copy is positioning work, not a submission package.

- Keep the three word-count methods labeled; rerun compilation, linter, readability, and audiobook checks after each manuscript beat.

### Revised Chapter 1 opening scene (current approved beat)

A wet plank cracked down at the footbridge. Fog still hung thick on Elk Cove Creek. A boy shouted. Iron shoes scraped the slick oak.

Joshua Brennan dropped the iron bar at his dam gate, snatched a six-foot ash pry-pole off the porch pegs, and ran down the rocky bank through the rhododendron.

Thirty yards below the stopped waterwheel, the narrow log bridge crossed his race ditch without a rail. Two animals had come up the cart road from the lower forty, where Joshua’s younger brother Jacob lived with his wife, Margaret, and the two boys they raised. Caleb, the elder at twenty-one, had led his father’s brown mare safely across the wet puncheons. Behind him, nineteen-year-old Matthew hauled on the halter of his young bay mule, boots slipping in the mud.

The mule had shied at the white spill of creek water. Both hind hooves hung over the downstream edge, six feet above jagged slate. The weight of four bushels—more than two hundred pounds of shelled corn—dragged its hindquarters sideways. Its front shoes gouged white splinters from the wet oak. Its belly sank hard onto the logs.

“Hold his head up!” Matthew shouted from the bank. “Don’t let him roll in that ditch, Uncle Joshua—I still owe twelve dollars on my half of that mule at Hoss Tyler’s!”

Caleb dropped the brown mare’s rein and jumped into the knee-deep icy water below the bridge.

Cold spray reached Caleb’s belt. He planted both boots on the slick bottom slates and braced a shoulder under the mule’s trembling hip, keeping its hind legs from striking the stone wall. Up on the planks Joshua jammed the heavy ash pole under the girth strap. He threw his weight across the butt end. Oak fibers groaned, holding the load an inch clear of the drop.

“Cut the bark tie on the off side,” Joshua told Caleb. “Leave the saddle.”

Caleb kept his shoulder tight against the heaving flank. He drew his clasp knife from his pocket, opened the blade with his teeth, and cut the twisted hickory tie holding the lower sacks. The two tow sacks, each holding two bushels, dropped onto dry gravel beside the ditch. Neither seam split. With more than a hundred pounds off the low side, the mule lunged forward at Joshua’s heave, caught level oak under both hind shoes, and scrambled trembling onto firm ground beside the mill sill.

Matthew wiped wet hair from his eyes and pinched the bottom corners of both fallen sacks to see whether any grain had spilled in the mud.

Caleb climbed out of the race ditch. Dark creek water streamed from his trouser cuffs. Before touching the corn, he walked to the mule’s hip and lifted the leather strap where a skipped buckle hole had rubbed the skin raw above the hock during the scramble. He drew the tongue one notch tighter and tucked the strap end.

“Should’ve let the old mare lead him close,” Matthew muttered, heaving one sack onto the mill porch. “Water’s loud after midnight.”

“Little water left to be loud,” Joshua said. He leaned the ash pole back against the logs. “Bring your father’s corn inside before the fog damps the cloth.”

### Change log — this review and sync

**Local source paths changed:**

- manuscript/01-the-water-is-right.md — Chapter 1 opening scene revised (the only manuscript beat changed this turn).

- canon/canon-v1.md — R-22 clarified and R-11’s protest framed as a story counter-record, not verified standalone authentication; chapter-map reference no longer calls the book seized.

- docs/act-1-beat-sheet.md — R-22 route, protest caveat, old §3163 language, and word-count labels refreshed.

- docs/act-1-style-audit.md — R-22 caveat and current count/method labels refreshed.

- docs/act-2-beat-sheet.md, docs/period-audit.md, docs/research-gaps-and-questions.md — R-22 and the relevant legal/research distinctions recorded.

- docs/bibles/character-bible.md — R-22 route, protest caveat, seized-book wording, and status updated.

- docs/pitch-and-blurb.md — copy revised to keep the land claim conditional, refresh progress status, and distinguish old references from current comps.

- docs/six-phase-editorial-report.md — this six-phase assessment and the current revised opening-scene text. tools/drive_stage.py — added the report to the repeatable Google Docs staging target list. tools/drive-manifest.json — points the audiobook entry to the refreshed Drive file and records the report Doc (1trrzFjv-mT1Rua8KZVRoOycpRF-JwW93S9CFYHUyr9E).

\*\*Generated dist/ files rebuilt:\*\* dist/revenue.md, dist/revenue.html, dist/revenue-audiobook.txt, and dist/revenue-six-phase-editorial-report.html. These are ignored build outputs, not source files.

**Drive Docs/files updated or created: Act One Beat Sheet (1ziIn4wPmx3O4N3wcuAcsQVCDYs6tQHzPo7O1RvIFByU); Act One Style Audit (1cpyVyXXhjD843i0tg9E_6mfqKP7T5LQ-krho4TAPbD8); Act Two Detailed Outline (1njb8-gq-yfna71t8KYQawzzOZfQMV1SH7p_U3nn85_w); Period Audit (1ILysTDbrdQMw7qeJcD-6dfvqFyZnWpwBb1bqsqVn0C4); Research Gaps & Rulings Log (19jnU88dMMKGWa8-OD3GcvAv8zLjsMqw1an_4A-TFVd8); Canon v1 (1LQwrfrieViHipktrC60fGM579UYWHpTVqGDaHl-y3vI); Bible — Characters (1a3Voz5-Uk-NLd141qUoAQXH_3OHJQREnqv_NXBaMkz4); Chapter 01 — The Water Is Right (1qcP7wrLMDZoh2sn1VQf29-GlB6r5saYbQyvGzNaAQHg); REVENUE — Manuscript (Compiled) (1KxzRl1-AFuwumHfH4Vf1Q2ZKDq7ZbIqHfDwvoArS8Go); Pitch & Blurb (1GOhNMQZIOY8CyM-VYh4r0sLCKXW327wG9zwJm3grcxI); refreshed audiobook script (1uSUk592L45X4aPkWe-1XHNnhoM1K3bEi); and this report (1trrzFjv-mT1Rua8KZVRoOycpRF-JwW93S9CFYHUyr9E).**

### Ready-to-continue checklist

- \[x\] Review all eight current chapters and the Act One style audit.

- \[x\] Record R-22 consistently in canon, outlines, audits, and character reference.

- \[x\] Keep the Chapter 1 opening sequence in the world before the government arrives.

- \[x\] Rebuild the Markdown, typeset HTML, and audiobook outputs; sync the compiled manuscript and refreshed TTS file.

- \[ \] Revise Chapter 6’s January legal passage in its own later beat.

- \[ \] Correct or reframe Chapter 3’s agent-authority statement.

- \[ \] Resolve Chapter 7’s March 4 subpoena/re-impoundment research gate before presenting it as settled procedure.

- \[ \] Correct Chapter 4’s court citation.

- \[ \] Add and verify current commercial comps; complete the full novel before querying.
