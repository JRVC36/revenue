# REVENUE — editorial revision log

> **Current author decision (2026-12-17):** Bell knows the appellate outcome of
> *Scott v. Battle* by the October 18 hearing and invokes it on state property law.
> This supersedes earlier conditional/provisional scene instructions below. Actual
> decision and circulation dates remain historically unverified; the case does not
> decide the federal forfeiture.

## Developmental revision pass — 2026-12-17

**Working changes, for author review; no wholesale approval assumed.** In order:

1. Tightened the aftermath of the deputy's death in Chapter 16 and the stuck-wagon
   sequence in Chapter 28. The pistol, paper, coat, horse, blanket and hat handoffs,
   Joshua's help, the road warning and the final unassigned blast remain.
2. Reduced explanation in the Chapter 1 rescue and mill conversation; the later
   store scene retains Matthew's exact debt and the whiskey/corn arithmetic.
3. Adjusted the brothers' speech around the water request and shortened Joshua's
   bond explanation in Chapter 5. Parrish's author-approved Chapter 4 threat and
   the deliberate warning gap were not altered.
4. Gave Margaret an entry recording Buchanan's visit and landmarks in Chapter 11,
   and a specific request to Bell in Chapter 26; neither implies a legal victory.
5. Reconciled the chapter map with the author's *Scott* decision, without treating
   its historical timing as verified. Unresolved legal and procedural gates remain.

This is a targeted first implementation across the five priorities, not a complete
line-by-line revision of all 28 chapters. The frozen proposal and baseline remain
unchanged.


## Read and compare

- **Current local manuscript:** [browser reading copy](../deliverables/REVENUE-full-manuscript.html) · [Markdown](../deliverables/REVENUE-full-manuscript.md). The [Act Three copies](../deliverables/REVENUE-act-three.html) cover Chapters 18–28.
- **Every exact chapter change:** [unified diff](editorial-revisions.patch). It is generated from the preserved chapter files and current `manuscript/` files; it does not depend on Git tracking the files. `python3 tools/build_revision_diff.py --check` verifies that it is current.
- **Earlier draft:** [pre-revision snapshot](../snapshots/pre-editorial-revisions/README.md), including all 28 original sources and the four earlier reading copies. The snapshot is not overwritten by the builders.
- **Why these changes:** [full-manuscript evaluation](full-manuscript-evaluation.md). That assessment and its line references describe the pre-revision draft, not the current chapter locations.

The requested pass initially revised **18 chapters** locally: 1, 3–9, 14, 16, 19, 21, and 23–28. After the author's decision to restore the original Chapter 9 line, **17 chapters** differ from the preserved baseline: 1, 3–8, 14, 16, 19, 21, and 23–28. Chapters 2, 10–13, 15, 17–18, 20 and 22 were not changed by the pass. The documentary epilogue remains unwritten. Prior versions of Chapters 9–13 received qualified primary approval; other later revisions have not been individually approved except where explicitly noted. Chapters 14–28 await broader author review. This pass is an editorial working draft, not historical, legal, or publication certification.

## What changed

| Chapters | Revision and intended effect |
|---|---|
| 1 | Make the toll Joshua's practice rather than an unverified exact 1878 statutory quotation; remove a misleading toll-paid notation and shorten the repeated economic calculation. Preserve the water choice, $6 lost opportunity, and distinct properties. |
| 3–5 | Distinguish Parrish's paraphrase, offer, and threats from an established judicial outcome; correct the collector channel and the *Dobbins* description; retain the coercion, the meeting, and Harper's warning. The author chose to keep Parrish's shorter Chapter 3 public briefing. At the author's direction, Parrish overstates the land threat in Chapter 4; Joshua recalls that the claim goes to court, and the actual outcome remains unresolved. The author chose to keep the current wording of that exchange. Remove one explanatory floor-sweeping sentence. |
| 6–7 | Remove the unsupported weight and questionable exact proof correction. Stage the January collector-channel summons, Tyler's production and protest, and a separately dated receipt rather than a statutory ten-day seizure. Qualify the March taking and appointment refusal, keep Joshua inside his sightline, and correct the flour-sack blocking. These remain fictional procedures requiring research. |
| 8–9 | In Chapter 8, strengthen Margaret's conviction that her father's deed is the only copy left while distinguishing her belief from an established fact about every possible copy. Separate a threatened land claim from a final judgment and correct the salt-sack reference. In Chapter 9, the author chose to restore Margaret's original, more certain line; neither her thought nor her assertion establishes the historical survival of records. |
| 14, 16 | Keep the hired man's deliberate ignition, but put flame in straw/chaff without asserting that spilled whiskey ignites. Trim a repeated treatment movement while preserving Joshua's aid, the death, and the unidentified shooter. |
| 19, 21 | Make Joshua's choice to carry Rafe's message visible, while preserving the mistaken signal and the lost sale. Show Tom working for pay at Gouge's and Caleb tending copper in April; relay June's news of men at the shed through Gouge's wife and Thomas. Their report does not establish what the men found or who fired on the road. |
| 23–24 | Align Margaret's sworn fire account with her Chapter 14 sight and hearing: whiskey runs and fire catches beside the kegs, without saying the whiskey itself burns. At the author's direction, give Sarah a firmer response: she wants the record to say where Lish was going, without endorsing Margaret's bargain or promising that the report will include it. Joshua tells Caleb he named the men and tells Margaret he already knew Matthew gave the day when he rode after him. Margaret adds to her earlier unfinished reply and puts it away; no news or delivery is invented. |
| 25–26 | Give Jacob's absence from the trial a concrete harvest choice and distinguish the liquor verdict from the unresolved road inquiry. The government offers Margaret's Harper statement to suggest a road connection; Bell objects, no admission ruling is shown, and the two land questions remain undecided. The exchange afterward gives her narrow answer a personal cost. |
| 27–28 | Let Joshua consider a partial extension and selling feed, connect the costs to earlier scenes, strengthen Morrow's reason to buy, and give Joshua a reason to seek work elsewhere without implying he was legally forced out. The author chose to keep Morrow's existing reasons and his disclosed acceptance of the unresolved risk. Tighten two wagon/handling beats while retaining help to strangers, his unsent note and the unexplained last blast. |

The compiler counts **96,603 body tokens** across the current 28 chapters (31,416 in 1–8; 32,360 in 9–17; 32,827 in 18–28). This `\w+` convention includes dialogue, excludes act and chapter headings, and is not a publisher's word count. Margaret's five viewpoint chapters are approximately 17.4% by the same method. The pre-revision count was 96,284.

## Continuity checked against the earlier scenes

- **Escalation and knowledge:** The new Gouge scene is in the first half of April 1881, before Jacob's April 21 release and April 25 return. Tom says he is paid for wood and water; he does not claim knowledge of a bond. In June Luke attributes the warning to Gouge's wife through Thomas and cannot say what officers found. Tom's October testimony specifies what he personally saw; the clerk's limited record search is a different source. Neither the June ambush nor the January 1880 deputy killing identifies a shooter.
- **Deputy's name — outstanding implementation:** R-9 calls for the fictional deputy killed in January 1880 to have a name other than Burns; the current Chapters 15–17 do not give him one. The point at which to supply it has not been selected. The 1879 deputy who shot Lish is to remain unnamed, and the draft does not establish whether they are the same man. Naming the 1880 victim must not identify his own shooter. The proposed reference to the historical Burns remains a research lead.
- **Joshua's account:** Chapter 21 shows him identify Caleb and Rafe, say he could not see who fired, and tell the deputy they went up the bank. In Chapter 24 he tells Caleb those facts and leaves the question about a future return unanswered; Caleb's reaction is based on what Joshua tells him, not unseen testimony.
- **Fire and the family:** Chapter 14 places Margaret within hearing near Parrish and the open barn, where straw catches and whiskey has run from the split kegs. Chapter 23 confines her statement to that encounter, and she separately tells Sarah and Harper. The 1879 seizure was March 4; the 1879 fire was November 17, **eight months and thirteen days later**, so the government lawyer's “eight months” is an approximation. In Chapter 24 Margaret's added line returns to the unfinished scrap begun in Chapter 11; her reply remains unaddressed and unsent.
- **Money:** In Chapter 10 Joshua sells meal made from corn he meant to keep for spring, but pays only $18 of $24 interest. In Chapter 24 he contributes $4 toward the first trip; in Chapter 25 four bushels bring $1.60 toward the second. Hoss's 1881 offer in Chapter 27 would leave the old $20 until spring and discuss the current shortfall; it is not a promise to extend every debt. The $500 sale allocates $449 to Hoss ($400 principal, $44 interest, separate $5 loan), $10 to Boone, $7 held for Bell and $34 to Joshua. After 25¢ in Chapter 28, he has $33.75. Bell has not yet been paid the $7, the deed-of-trust release is not shown completed, and the federal land matter is not resolved by the private sale.
- **Protected constraints:** Two close viewpoints remain; Joshua does not disclose the protected family subtext. Caleb gives himself up to the court. No train is shown; the final sound is not assigned a source, and Joshua's note stays in his book.

## Relationship to the frozen 1–17 proposal

The earlier [51-edit proposal](../editorial-review/README.md), its decision sheet, compiled outputs and ZIP remain separate and unchanged; the user did **not** approve that proposal wholesale. For the whole-book pass, **E02–E42 and E49–E51** were individually selected and replayed against the preserved baseline: 44 replacements. The author subsequently chose to reverse **E42**, restoring the original Chapter 9 line. Of the original 44, 38 proposed `after` fragments remain exact in the current chapters; **E03, E14, E15, E26 and E37** received further independent wording changes. E15 was adapted after the author chose a deliberately overstated threat; E37 was adapted to strengthen Margaret's conviction about the deed. The toll passage was separately revised in the same general direction as **E01**, but not by applying E01's exact proposed replacement. **E43–E48**, the six Chapter 11 honorific changes, were not applied. The exact diff includes the retained overlaps and all other changes; the frozen proposal's decision sheet remains a historical artifact, not the live approval record.

The frozen proposal's original verifier reads `manuscript/` and will correctly report changed hashes against the revised working sources. To verify that artifact without changing it, run `python3 tools/verify_frozen_proposal.py`: it checks all 28 preserved chapter hashes and four earlier reading copies, matches the first 17 against the proposal's own manifest, and invokes its original verifier against that baseline. It does not build or approve the proposal. `python3 tools/package_editorial_review.py --check` checks the separately packaged ZIP.

## Author decisions since the revision pass

- **Chapter 26 / *Scott*:** Use the appellate decision in Bell's argument if its availability by the
  October 1881 hearing is verified; otherwise revisit the scene. Its timing and circulation remain open.
- **Chapter 25 / Jacob:** He stays home to bring in the corn rather than attend Caleb's trial.
- **Chapter 8 / tubs:** Keep the destruction in the story and research the authority and practice; no
  conclusion about legality or deliberate misconduct has been made.
- **Chapter 7 / flour sacks:** Keep them at Hoss's store when Joshua rides; their later fate remains unstated.
- **Chapter 4 / land threat:** Have Parrish deliberately overstate his claim as a pressure tactic, without
  presenting it as settled law. Keep the current wording: Parrish says the mill will go with the barn;
  Joshua recalls that the land claim goes before a court, and Parrish shifts to its cost. This approves the
  exchange as story, not its asserted legal outcome; the legal research remains open.
- **Chapters 4–5 / warning:** Keep the gap after the first warning begins; add neither a bridge nor a full
  conversation.
- **Chapter 14 / fire:** Keep the revised straw-and-chaff fire and the hired man's deliberate ignition;
  review the wider fire mechanics separately.
- **Chapter 9 / deed:** Restore Margaret's original line, “There isn’t another. The book at Boone burned.”
  It has been restored in the local chapter and reading copies. It is her assertion, not independent proof
  that no other copy survived.
- **Chapter 26 / aftermath:** Keep the quiet disagreement with Joshua and Margaret's control of the deed
  parcel; retain her narrow answer and the unresolved case.
- **Chapter 19 / Gouge's:** Keep Joshua's observed encounter with Tom and Caleb, grounding Tom's later
  testimony without implying he knows the legal status of a bond.
- **Chapter 24 / Joshua and Caleb:** Keep Joshua's disclosure that he named Caleb and Rafe but could not
  see who fired, and Caleb's unanswered question about returning to the mill.
- **Chapter 27 / sale:** Keep the practical reckoning over past costs, feed and Hoss's offer. Joshua chooses
  to sell; neither automatic foreclosure nor a resolution of the land claim is established.
- **Chapter 19 / Rafe's message:** Keep the added exchange showing Joshua weigh the errand against his
  meal delivery before carrying Rafe's request to Larkin.
- **Chapter 24 / Margaret and Matthew:** Keep Margaret's question about what Joshua knew when he went after
  Matthew, and his answer. Joshua's first spoken identification remains in this chapter.
- **Chapter 27 / departure:** Keep Jacob's offer of room and Joshua's concern about being another mouth to
  feed; he intends to look for work across the gap.
- **Chapter 24 / Margaret's reply:** Keep her quiet addition of an unseen line to the unfinished reply;
  it remains put away with Matthew's letter, with no invented news or address.
- **Chapter 26 / Harper statement:** Keep the lawyer's explicit proposed link to the road; the objection,
  lack of a shown admission ruling and open research on admissibility remain.
- **Chapter 5 / swept floor:** Leave the explanatory sentence about the thirteen men cut; keep the sweeping
  and the water crossing the boundary.
- **Chapter 21 / Gouge's warning:** Keep the named route: Luke says Gouge's wife told Thomas that the men
  came to the shed and sent him to warn Caleb. Luke does not know what the visitors found.
- **Chapter 27 / return home:** Keep Jacob asking what the court asked Margaret, her account of her narrow
  answer, and his question about whether they will ask her again. The land case remains unresolved.
- **Chapter 1 / economic comparison:** Keep the shortened corn-and-whiskey paragraph; its prices and yield
  remain fictional estimates, not verified quotations.
- **Chapter 8 / deed narration:** Strengthen Margaret's conviction while keeping it a belief, not an
  assertion about all surviving records. The working sentence now says, “She had never seen another copy
  of her father’s deed, and she was certain this was the only one left.” The Chapter 9 line stays unchanged.
- **Chapter 25 / verdict:** Keep Margaret's question about Parrish and Sloan's distinction between the
  distilling-and-spirits verdict and the unresolved road questions.
- **Chapter 3 / public briefing:** Keep Parrish's shorter paraphrase of the bond and land claim rather than
  restoring an apparently verbatim legal reading. His account and period particulars still require research.
- **Chapter 23 / Sarah's response:** Give Sarah a firmer voice about what she wants remembered, without
  making her endorse or forgive Margaret's bargain. The working addition has her ask that the record include
  where Lish was going: “He was on his way to the store.” This is Sarah's wish, not a promise that the report
  contains it; the precise new wording remains for author review.
- **Chapter 27 / Morrow's purchase:** Keep his existing reasons: a mill for his son, the family's long haul,
  and the advice he seeks before accepting the disclosed, unresolved claim. The $500 sale remains Joshua's
  choice, not a final determination of the claim.

These decisions do not approve the rest of the chapters or the separate frozen proposal. They are also
recorded in [canon](../canon/canon-v1.md). The exact Chapter 9 line was restored locally after the author's
choice; the current Chapter 4 wording of Parrish's overstated threat was subsequently kept. The new
Chapter 8 sentence and Sarah's added Chapter 23 lines are working wording for author review. The latest
Chapter 3 and 27 choices retained existing prose. Full-book and Act Three reading copies and the exact
diff were rebuilt; no Drive copy was updated.

## Historical and procedural questions still open

1. **Book process:** The [1876 act](https://www.govinfo.gov/content/pkg/STATUTE-19/pdf/STATUTE-19-Pg143.pdf) supports transfer of relevant supervisory duties to collectors rather than a blanket transfer to agents. The January collector-channel event and return date are story choices, not proof of the form, custody authority, protest or admissibility. The [March 1879 amendments](https://www.govinfo.gov/content/pkg/STATUTE-20/pdf/STATUTE-20-Pg327-2.pdf) create a separate question about the March re-taking and any qualifying trigger.
2. **Land, trial and sale:** The federal court schedule supports regular third-Monday Statesville terms, not the fictional sittings or procedures. Verify counts, penalty, witnesses, custody, sentencing, inquiry, admissibility, joinder and notice, deed-of-trust satisfaction, transfer during a claim, and a named third-party right of way. Margaret's land statement remains merely offered and objected to; no admission or final property ruling is shown. The availability of *Scott v. Battle* by October 18, 1881 is unresolved; per the author's direction above, use the decision if its availability is verified and otherwise revisit the provisional treatment. State conveyance cases and [*Dobbins' Distillery*](https://supreme.justia.com/cases/federal/us/96/395/) do not automatically decide this fictional federal forfeiture.
3. **Destroyed tubs:** The author chose to keep the six tubs' destruction while authority and practice were researched. **Research correction:** The [March 1, 1879 amendment](https://www.govinfo.gov/content/pkg/STATUTE-20/pdf/STATUTE-20-Pg327-2.pdf) to R.S. §3332 expressly permits seizure-time destruction of fermenting or mash tubs in specified circumstances, separate from post-judgment destruction. Its conditions—including value, daily producing capacity, impracticability of removal, witness and sworn report—are not established for this raid; 80 gallons is the kettle's volume, not daily output. The amendment specifies no later commencement; a contemporary Supreme Court decision gives the ordinary default as the date of approval. Whether news or instructions reached these officers remains unverified. No conclusion about this fictional act's legality or intent has been made; see [the period audit](period-audit.md#raid-destruction-research-lead).
4. **Measurements and material history:** Check the operative 1878 mill-toll enactments: the [current North Carolina statute](https://www.ncleg.gov/EnactedLegislation/Statutes/HTML/BySection/Chapter_73/GS_73-2.html) lists the fractions and earlier statutes but is not by itself a transcription of the 1878 law. Check the period gauging table and instrument, ignition conditions, weapon and wound details, local travel, work, prices and fees. The Boone fire does not prove exclusive survival of Margaret's deed.

Further sources, invented particulars and research leads are in the [period audit](period-audit.md), [Statesville checkpoint](statesville-land-claim-research.md), and [Act Three review](act-3-draft-review.md). Some older entries preserve earlier author rulings or draft descriptions and should be read with their later qualifications.

## Build and review boundaries

Both local reading-copy sets are deterministic, source-parity checked builds; the exact diff is reproducible and tested by applying it to a temporary baseline and reversing it. The preserved proposal and its ZIP are separately verified against their historical baseline. Automated checks flag **one human warning whistle** in Chapter 19 and seven context-dependent notes; these are prompts, not a claim of historical or literary correctness. Readability diagnostics still flag rhythm and legal terms in context; an author read, ideally aloud, remains appropriate. No new audio was generated; the shared TTS converter has known word-corruption defects.

**Drive was not updated or merged in this pass.** The existing Google Doc and uploaded HTML predate these revisions, although their earlier export matched the preserved baseline at the time. They may also contain later comments, suggestions or edits that were not checked. Compare the relevant Drive revisions before replacing or incorporating them; see [Drive status](drive-sync-status.md).
