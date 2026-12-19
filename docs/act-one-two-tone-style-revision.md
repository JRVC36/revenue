# Act One–Two tone and style alignment

This pass applies the approved plan in `act-one-two-tone-style-evaluation-and-plan.md` to the current manuscript. It uses selective cuts and additions rather than a fixed percentage or a wholesale rewrite. Chapters 1 and 9 were left unchanged, including the trough ending and the previously approved Chapter 9 revisions.

## Act One

- **Chapter 2:** Compressed the initial blast and survey-route description, Hendrick's demonstration of the magnetic instrument, and the cutting of the oak. The survey, its implications for land and new work, Caleb's stakes and Matthew's attention to wages remain.
- **Chapter 3:** Reduced travel and room inventory around the arrival at Bakersville. The register's books, Parrish's law books and weapon, his institutional argument, the riders' discussion of land and debt, and the final water-and-barn image remain.
- **Chapter 4:** Trimmed precise body positions and inventories around Parrish's visit. His offer, his claims and Joshua's refusal remain; the keeping-money sheet still does not establish the boy's parentage.
- **Chapters 5–7:** Reduced repetitive composure cues and small gestures. Harper's warning, Hoss's protest, the certified-document issue, the view through Tyler's partition, Matthew's settled debt and his unfulfilled request for work remain. No new bargain or amount was added.
- **Chapter 8:** Shortened selected staging and cleaning details without changing Margaret's viewpoint, the seizure, the death or the land notice.

## Act Two

- **Chapter 10:** Reduced handling around the grinding and wagon, while adding a restrained sensory link between the coarse chop and Jacob's earlier grinding. The work in Margaret's field and Joshua's missed wagon remain decisions with costs.
- **Chapter 11:** Condensed parts of the household inventory while preserving Margaret's control of her deed, her cart decision and Matthew's letter. The particular way Matthew formed a letter remains hers to notice.
- **Chapters 12–15:** Tightened selected handling and approach beats and introduced small variations in texture and dialogue. Tom's challenge, Matthew's beating and care, the fire's sightlines, and Hoss's later copy remain. The copy records payment, not what Matthew told Parrish.
- **Chapters 16–17:** Restored Joshua's reholstering of the dead deputy's pistol so his later account has an on-page referent, and clarified that Joshua remains mounted as he crosses the ice before the shooting. Condensed the subsequent transport without changing Joshua's silence or the unseen shot. Kept Jacob's letter and the passing seasons.

No new scenes, legal outcomes, shooters or factual historical claims were added. The epilogue is unchanged, and the land proceedings remain distinct from whiskey convictions and unresolved shootings. Historical and legal questions identified in the existing audit remain open. The local manuscript changed after the last Drive snapshot.

## Verification and limits

Rebuilt the full and Act Three reading copies and the revision diff; their checks and the frozen-proposal verifier pass. Unit tests include a narrow Chapter 16–17 pistol-handoff check. `tools/check.py --stats` was also run: its current all-manuscript sweep exits 1 with four BAN hits outside this Act One–Two revision—filter expressions in Chapters 21 and 27, and two abbreviated titles in the intentionally unchanged documentary epilogue. It also reports warnings and notes. These are linter findings, not proof of historical error; the full and Act Three reading-copy builders themselves succeeded. No independent reader or read-aloud evaluation was performed, so the effectiveness of the tonal alignment remains for author review.
