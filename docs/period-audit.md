# Period Audit — *REVENUE*

**Status: v1 — audit of the OUTLINE, plus the ledger for every year the book will print.**
**Verdict: the 1878–1881 frame is sound and better than the author thought; the failures are not
anachronisms, they are an unlabeled war, one misnamed agency, a legal mechanism nobody wrote down, and
a railroad that has not arrived yet.**

**Research and sync caution:** The Drive Gate 1 and Gate 2 findings are included in §§9–10 below,
alongside the later Chapter 9–12 research. Descriptions of the Statesville premises, actual sittings,
criminal penalties, land filing, apparatus sale, and book custody are not established local practice.
The [Chapter 9 research checkpoint](statesville-land-claim-research.md) records current limits. The
complete Drive audit as retrieved is preserved in [the reference snapshots](drive-snapshots/README.md);
its older claims about automatic sentencing do not supersede the later checkpoint.

**Later local editorial pass:** `docs/editorial-revisions.md` records the implemented changes and remaining
research. Chapters 3, 6, and 7 now stage the R-22 collector-channel story route; the dated return is not a
statutory ten-day entitlement. The legal form, custody, March re-taking, protest, and admissibility remain
open. Margaret's old deed is not established as the only surviving copy; her fire statement describes flame
beside the kegs and whiskey running, not ignited whiskey. In the October hearing the statement is offered and
objected to, without a shown admission or final decision. Older dated audit entries describe earlier drafts
or author rulings, not a historical certification of the revised prose. No Drive copy was updated.

Format is the house format from *The Bound Tree* `period-audit.md`: finding → severity → what to do.
Severity: `MAJOR` = breaks the book's authority if a reader knows the period · `MINOR` = fix in the
draft · `NOTE` = already resolved, recorded so it doesn't drift back.

---

## 1. Resolved by ruling (canon §1)

| # | Finding | Severity | Resolution |
|---|---|---|---|
| A-1 | The outline is a stage outline (SETTING/TIME/cast-with-ages), the author's standing ruling is prose. | MAJOR | **R-1.** Novel. Stage idiom is *translated*, not preserved: setting → weather, ground, labor; "they exit" → what the body does on the way out; the age list → facts shown through work and debt. Working subtitle: *A Novel · Western North Carolina · 1878–1881* (1878–1882 was proposed at R-2 and pulled back in by R-5). |
| A-2 | Zero railroading in a western-NC 1880s novel, and the author's instinct to add it. | MAJOR | **R-2.** ET&WNC is present as approach: grading powder, a federal surveyor's transit, men who leave for the grade. **No rails, no whistle, no train on the page before mid-1882.** Elk Park is not reached until June 1882; Boone not until 1919. |
| A-3 | The engine of the plot is "90 cents a gallon" treated as a moral abstraction. | MAJOR | **R-3.** The engine is **forfeiture of the land**. The triable question is not "does Jacob owe" but **did Harper know and permit**. Every downstream decision (POV, Margaret's standing, the barn fire, the trial, the pardon) is now driven by this. |

## 2. Fixed at the outline level

| # | Finding | Severity | What to do |
|---|---|---|---|
| B-1 | **"the Whiskey Rebellion"** used of 1878–81 (Act Three). | MAJOR | That name belongs to 1791–94 in western Pennsylvania and to nothing else. The 1877–1885 trouble was **the moonshine war**; a North Carolina paper in 1878 called it a **whiskey rebellion** in lower case, with no "the", and it did not stick. In narration: "the trouble on the liquor tax," "the moonshine war." `tools/check.py` BANs the capital-R phrase. |
| B-2 | Agents called the **IRS** and the "federal tax authority." | MAJOR | **Internal Revenue Service is post-1913.** Through 1882 the agency is the **Bureau of Internal Revenue**, in the Treasury Department; its men are *revenue agents*, *inspectors*, *gaugers*, *deputy collectors*; mountain speech says **revenuer** and mostly means a man with a badge and no money. `BAN`. |
| B-3 | Judge **Albert G. Walker**, "federal judge, Asheville." | MAJOR | Wrong man, wrong town. Walker sat in the Eastern District and was removed in 1872 over the Ku Klux Act. **Western District of North Carolina** was created 4 June 1872 and its only judge in 1878–82 was **Robert Paine Dick**, a Grant appointee and ex-Confederate legislator who had been barred from the bench by the ironclad oath and was later praised for "a kindly temper in administrating the internal revenue laws." **There was no federal courthouse building in Asheville until 1892**; terms were held in the county seats — for our district, Statesville sat on the **third Mondays of April and October**. This is the best fact in the audit: the judge is a reconstructed Confederate who enforces the law gently and precisely, and the court has to travel to a courthouse it rents. |
| B-4 | "Astill still hidden in the woods for six years." | MINOR | The cove has not had a war since April 1865; the 1878 men were not hidden from *war*, they were hidden from *the revenue*. If "six years" stays, the war being described is not the Civil War. Keep the line only if it means **the six years since the 1872 creation of the district** — which is a much better reading: the cove has had a federal office in its county for six years and has spent them not caring. |
| B-5 | Matthew: "He'd rather be anywhere else, doing **any other job**." | MINOR | A farm boy in 1878 Mitchell County (`Cranberry Township`) has no wage market in the cove itself. Cut or convert: *he would take the grade work over in Carter County, the lumber yard, or the ore pits at Cranberry Forge* — which seeds R-2 and R-15 together. |
| B-6 | Two acts both titled "THE RECKONING." | MINOR | Structural, not historical, but it is a real defect in the source: Act Two and Act Three collide. Act Three becomes **"THE RECKONING"** alone; Act Two is retitled (open choice — "THE INFORMER," "THE WEIGHT OF IT"). |
| B-7 | Act One says the "Whiskey Rebellion" is "simmering" in 1878 while Act Three calls 1881 the same war. | NOTE | Consistent with the real chronology (Raum's crackdown begins **August 1876**; the 1878 pardon fails; Redmond's gang is active 1878–81), so nothing to cut — only the name to fix (B-1). |

## 3. Verified facts the book may print as-is

| Fact | Print form | Source standing |
|---|---|---|
| Tax rate | **90 cents on the proof gallon**, in force 3 Mar 1875 – 27 Aug 1894 | `VERIFIED` ([Act of 3 March 1875, ch. 127 §1, 18 Stat. 339](https://en.wikisource.org/wiki/Page:United_States_Statutes_at_Large_Volume_18_Part_3.djvu/369); TTB historical rates). The law also taxes a wine gallon when below proof. Rate is the same in every year of the book — do not let a character say it went up. |
| Rate math | Chapter 1 estimates `16 bu` of corn → `~20` physical gallons near 100 proof and `$12.50` in gross store trade; at exactly 100 proof, 20 proof gallons × 90¢ = `$18` excise for comparison | `INVENT` batch estimate; the rate is `VERIFIED`. The bead does not measure exact proof. See the Chapter 1 corn-and-proof note; say it in corn and gallons, never in "the tax burden." |
| Forfeiture | The revenue provisions reach specified premises connected with the distillery; the scope turns on the applicable law, use, interests, and proof. *Dobbins* involved an owner who knowingly leased for distilling but did not know of the tenant's fraud; *Stowell* (1890) is a later research comparator. | `LEAD`/`OPEN`: a named tract is not automatically condemned in full. See Gates 1–2 before treating Margaret's forty acres or Joshua's separately owned mill as forfeit. |
| Registration was a property test | No distiller's bond unless the owner is **seised in fee simple, free from any mortgage, judgment, debt or lien whatsoever**, else **the written consent of every lienholder**, the United States' lien first (Act of 27 July 1868 §8, 15 Stat. 125) | `LEAD`. This answers the modern reader's "why not just register?" with a period answer that indicts the law: **a mortgaged mountain farm cannot legally be a lawful distillery, and the only lawful path needed the creditor's signature** (canon R-6: the creditor is the man who also grinds their corn). |
| Landlord, tenant, and knowledge | In *Dobbins' Distillery*, the owner knew the premises were leased for distilling even though he did not know the tenant's fraud. The case does not itself decide Margaret's claim or Joshua's separate parcel. | `LEAD`: do not treat ownership or a mortgage as an automatic finding of knowledge, or an unadjudicated claim as a completed forfeiture. |
| No still in a dwelling | Section 12 of the 1868 Act forbids a still in a dwelling or certain connected premises. | `LEAD`: a possible basis for charges; the presence of a still does not by itself adjudicate every acre of a land claim. |
| Bond and notice amounts | Distiller's bond $300; notice of intent to distill posted 10 days before, at the agent's office | `LEAD`, partial. Pin down the posted-notice form before printing the wording of a notice. |
| Penalties | The 1878 printed R.S. §3281 and the 1875 Act §16 give different minimum fines and imprisonment for overlapping offenses. Their relationship in April 1879 and any intervening changes remain unresolved. | `OPEN`. Jacob's two years and unspecified fine are fictional; do not present a definitive 1879 range or an automatic release as verified. See `docs/statesville-land-claim-research.md`. |
| A creditor's book as evidence | R-22 selects a collector-channel summons and dated receipt for January as a fictional story route; the ten-day interval is not statutory. Tyler's protest remains a story object, not a verified authentication rule. | `OPEN`/`MAJOR`: local form, custody/return, March re-impoundment, any §3173 trigger, protest, certification, and admissibility remain open; see Gate 2 below. The omitted Folio 114 alone does not prove fraud. |
| Informer money | **Moieties repealed** for claims accruing after 1 Aug 1872; payments thereafter were **discretionary** by the Commissioner with the Secretary of the Treasury's approval, capped at one moiety and $5,000 per case, and **no right vested until the money was fixed and paid** | `LEAD` (Syllabus by the Court; *United States v. Morris*, 26 F. Cas. 1323). This is why Matthew's "he wasn't paid" is period-correct — and it must be written as the *system's* lie, not as one white man's: the law changed six years before Matthew was born into it. |
| The pardon | A **blanket federal pardon** in 1878 for revenue offenses; many kept distilling anyway; *Tennessee v. Davis*, 100 U.S. 257 (1879) on federal enforcement jurisdiction | `LEAD`. Act One's "prohibition failed / the pardon failed" beat is real. |
| Violence scale | WDNC: **Deputy Marshal W. Burns shot in the back from ambush, 13 Apr 1874**; **C. B. Brockus killed 14 Feb 1893** in a prison rescue — that is the district's toll in a decade and a half. Nationally ~**25 agents killed 1876–80** (~6/yr) against ~20/yr deputy marshals dying in the West. | `LEAD` (US Marshals Service history; counts via secondary). **Used to deflate Act Three, not inflate it:** our book's murder is the *unusual* event, and the marshal's response is paperwork because paperwork is what the Bureau had. |
| Redmond | b. 1854 (so **24** at his killing of Dep. Marshal Alfred Duckworth, 1 Mar 1876, **Transylvania County**, not McDowell); captured 7 Apr 1881; tried from **25 Aug 1881 on eight counts of selling liquor and two of conspiracy — not for the killing**; sentenced to **10 years at Auburn and $2,600**; pardoned by Arthur, 1884; d. 1906 | `LEAD` (NC Dept. of Natural and Cultural Resources; ECU on the 1881 Cobb campaign pamphlet; *NC History* on the 1879 dime novel). Epilogue correction for Caleb: **the mountain's own outlaw celebrity is a print product** — the 1879–81 dime novel and campaign pamphlet exist; the cove's legend of Caleb must arrive the same way, through paper. |
| Moonshine vocabulary in NC | The men were called **blockaders**, their product **blockade whiskey** (wartime blockade carryover); "moonshiner" only became common in the late 1870s via outside press dispatches | `LEAD` (Horace Kephart, *Our Southern Highlanders* ch. VI; Dan Pierce, *Our State* / *Corn from a Jar*). **RULED → R-17:** `blockader` / `blockade whiskey` on the mountain (verbs *making* / *running* at the family's own tub); *illicit distiller* in Bureau paper; `moonshiner` / `moonshine` in outside print only. |
| Rail head in the book's last year | **Hampton, TN, 22 Aug 1881** is the nearest laid steel to Cranberry Forge / Elk Park in Oct–Nov 1881 (**15.5 air miles / ~19.9 rail miles**, behind the 1,500-ft rock walls of **Doe River Gorge** and State Line Gap); Elk Park is not reached until mid-June 1882. Consequence: **no whistle, no engine sound carries into the cove in 1881**, while 1880–81 black-powder blasting in Doe River Gorge, Roan Mountain (6.7 air mi), and Shell Creek *is* within earshot across the state-line ridge (canon R-5, R-15) | `LEAD` |
| Railroad chronology | chartered TN 24 May 1866 (5-ft gauge) → ~5 mi by Apr 1870 → abandoned 1874 → East Tennessee & Western North Carolina Railroad, **3-ft gauge, chartered 6 Mar 1879** → construction from **Sept 1880** → Johnson City–Hampton **22 Aug 1881** → **Elk Park mid-June 1882** → **Cranberry 3 July 1882** → Boone 1919; telegraph along the line 1883 | `LEAD` (ETSU archives corporate entity; American-Rails; local histories). The 3-ft gauge is why the line could be built by hand through that canyon, and why it could reach Elk Park before Boone. |
| Court calendar | The 1872 act scheduled WDNC circuit and district terms at **Statesville on the third Mondays of April and October**. | `LEAD` / `INVENT`. Those Mondays were **21 April 1879** and **17 October 1881**. R-13 uses them as the story's sittings, but no minute book has established an actual sitting or excluded later changes. Jacob's two-year sentence and **21 April 1881** release are story dates, not proof of automatic release. See `docs/statesville-land-claim-research.md`. |
| A married woman's land was her own | NC Const. 1868, Art. X §6: property owned before marriage "shall be and remain the sole and separate estate and property of such female, and shall not be liable for any debts, obligations, or engagements of her husband," devisable/conveyable "as if she were unmarried" (with the husband's written assent) | `LEAD` — quoted in *Perry v. Stancil*, 237 N.C. 442 (1953), which recites the 1868 text; **pull the constitution itself and the 1868–69 implementing act before printing a line of the clerk's dialogue.** This is the foundation of R-7. |
| A wife's conveyance or husband's lease required a privy examination | Under **N.C. Laws 1848–49, ch. 41** (quoted in *Perry v. Stancil*, 237 N.C. 442), a husband could not lease his wife's real estate even for a term of years *"except by and with the consent of his wife ... ascertained and effectuated by privy examination,"* nor could any execution against him sell her land; under **NC Const. 1868, Art. X §6**, ***Towles v. Fisher*, 77 N.C. 443 (1877)**, and ***Scott v. Battle*, 85 N.C. 184 (1881)**, a married woman could not convey or charge her separate real estate — **even by estoppel or implied consent** — without written spousal assent and a certified privy examination (live until G.S. 47‑14.1, 7 Feb 1945) | `LEAD` (NC Supreme Court reports & statutes). **R-20, provisional draft:** Margaret produces her folded pre-1861 Watauga deed and raises the limited search for an examination. The fire does not prove exclusive survival of her copy, and the search does not prove no relevant record exists anywhere. The state cases do not decide federal forfeiture; the date and circulation of *Scott* are open. The `"the tract remains in contest"` line is intended for the unwritten *E1*. |
| Dower was *restored* in 1868 | North Carolina limited dower to land the husband owned at his death from 1784; the 1868 constitution returned to the common-law measure (land owned at any time during the marriage), which is why relinquishment had to be pleaded and certified again | `LEAD` (secondary legal-genealogy survey; **needs the session-law cite before the word "dower" appears in the manuscript at all**) — R-7 makes dower unnecessary to the plot, so if the cite cannot be found, do not print it |
| The Bureau policing its own agents | After the Whiskey Ring broke in 1875 the Treasury under Raum (from Aug 1876) pursued agents as well as distillers; the supervisors of internal revenue whose patronage had made the Ring possible were abolished by the Civil Service Act of 1883 | `LEAD`. The **1876–82** mechanics of an inquiry into an agent are what R-9 depends on: verify ask **R-18** before drafting the letter, because a Department that could not yet remove a man at will is a different antagonist than one that could. |
| State exemptions vs. the United States | The modern rule is categorical ("No provision of a State law may exempt property… from levy for the collection of any Federal tax"), and the 1880–81 Supreme Court holding behind it is generally cited for the proposition that a state homestead exemption cannot be set up against a federal judgment | `LEAD`/unverified for the 1878–81 form. **Q: does it belong in the book at all?** Under R-7 Margaret does not need an exemption argument — so keep this out of the trial chapter unless the citation is found (ask R-16) |
| Cask marks | heads and hoops branded "U.S."; "A" stamped on a tierce, "B" on a hogshead; rectifiers' and dealers' bonds $2,000; retail-dealer bond $100 | `LEAD`. Good texture; only print a mark we can say why a character notices it. |
| NC public-mill tolls & measures (Ch. 1) | The [current statute](https://www.ncleg.gov/EnactedLegislation/Statutes/HTML/BySection/Chapter_73/GS_73-2.html) states maxima of one-eighth for grinding corn or wheat and one-fourteenth for chopping grain and lists earlier enactments, as well as later amendments. Fifty-six pounds yields seven and four pounds at those fractions. | `LEAD` / `OPEN`: the present text and historical citations are not themselves a transcription of the law operative in 1878. Check the Revised Code and intervening session laws before certifying that exact period rule. The revised Chapter 1 gives Joshua's own tolls without declaring the statutory maxima. |
| NC legal & mortgage interest rate (Ch. 1) | Legal rate in NC in 1878 was **6% per annum** (up to **8%** only if expressly stipulated in writing for money loaned; usury above that unrecoverable) | `LEAD` (N.C. Laws 1876–77, ch. 91; *The Code* § 3835; *Hughes v. Boone*, N.C. Supreme Court). Joshua's mortgage in Ch. 1 is **$400 principal** at **6% ($24 annual interest, due 10 November — falling Sunday in 1878, paid Saturday 9 Nov / Monday 11 Nov)**. |
| Cranberry iron belt & 1878 narrow-gauge location survey (Ch. 2) | **Cranberry Iron & Coal Co.** chartered NC **28 Feb 1873**; **Pardee, Hoke & Co.** / **Pardee, Firmstone & Co.** (~3,500 acres on the Cranberry ore belt, $175,000) purchased the unfinished 1866 ET&WNC charter **10 Sept 1875** and had northern engineers on the Cranberry–State Line Gap divide (`Elk Creek / Doe River watershed`, 2 mi NW of Cranberry Forge) in **spring–autumn 1878** ahead of the **6 Mar 1879** 3-ft re-charter, testing intensely polaric magnetite with **dipping needles** and opening **60–75-ft contour rock cuts** with hand-drilled black powder | `VERIFIED` / `LEAD` (*Engineering and Mining Journal*, **20 April 1878** special correspondence; Tenth U.S. Census Mining Report visit **April 1880**; W. C. Kerr, *Geological Survey of N.C.* [1875]; J. B. Killebrew, *Iron and Coal of Tennessee* [1881], collected in Col. W. C. Schneck, *Documentary History of the Cranberry Iron Mine*). Note: the 14-ft main tunnels and 35 company houses date to **August 1881** (*Charlotte Democrat*, 19 Aug 1881), not 1878. |
| Abolition of Supervisors (1876) and book process | The enacted 1876 transfer placed §3163 transfer/suspension powers with the Commissioner and other supervisors' §3163 duties with district collectors, not agents. The 1879 Manual p. 8 directs an agent to apply to the proper collector. | `VERIFIED` for the transfer as recorded in Gate 2; the revised Chapters 3, 6 and 7 use R-22's fictional story route, not verified W.D.N.C. custody or evidence practice. |

## 4. `OPEN` — cannot be printed until researched

Full asks with "what I need back" in `docs/research-gaps-and-questions.md`; the load-bearing five:

1. **Redmond's trial record** (8/1881, which courthouse, verdict text) — sets the epilogue and Caleb's template. `MAJOR` if skipped.
2. **WDNC term docket / local paper 1878–82 for real revenue cases** — the trial chapter should be an adaptation of a real case, not invention. `MAJOR`.
3. **ET&WNC "Watauga Memorial" claim that the line reached Watauga Co. by 1879 and was halted by the 1880 financial crisis** — if true, a surveyor could legally stand in our cove in 1878–79 with federal money behind him, which is R-2's whole Act One. `MAJOR`.
4. **The 1880 U.S. Census schedules for `Cranberry Township, Mitchell County`** (pop. 1,174 incl. Elk Park village; R-15) — household size, corn and whiskey, illiteracy, mules, church membership: the numbers the book implies when it says "twelve families." `MINOR`.
5. **Whether any federal troops were called into western NC 1878–82, and by whose request.** Without this, Act Three's "the President sends troops" is an invention and must be softened; the Georgia precedent is unverified. `MAJOR`.

13. **What civil work was under way within hearing of the cove in autumn 1881** — the ET&WNC black-powder rock cuts up Doe River Gorge, Roan Mountain, and Shell Creek toward State Line Gap (4–7 air miles across the ridge under **R-15**), Cranberry mine pit work, or Yellow Mountain Turnpike blasting. Canon R-5 makes the book's final sound a grading blast or a hammer, and R-15 puts the railroad's actual approach right across the state-line ridge. `MINOR` (safe generic available) — **but it is the last sentence of the novel.** *What I need back:* Mitchell County court/commissioners minutes 1879–1882 (**Bakersville**) for road overseers/blasting, and any 1881–82 east-Tennessee paper notice of ET&WNC blasting between Hampton and State Line Gap. `OPEN` **R-13**.

15. **The deed that made Margaret's forty acres hers.** R-7 rests the book's legal spine on a married
     woman's separate estate, and **R-15** pins the courthouse: postwar instruments (1866–68 deed, Joshua's
     mortgage) are at **Bakersville (`Mitchell County`)**, while any pre-1861 root deed in her box was filed in
     **Watauga** (Boone, burned **23 Mar 1873**) or **Burke** (Morganton, burned **Apr 1865**). `MAJOR` — this
     is the most load-bearing unverifiable object in the project. *What I need back:* **Mitchell County
     (`Bakersville`)** deed book index entries 1861–1875 (checking also what survived the 1907 courthouse move)
     for a conveyance to or from a married woman, and one complete sample certificate of private examination
     so I can copy its wording rather than invent it. `OPEN` **R-15**.
16. **Whether a North Carolina homestead exemption could be pleaded against the United States in 1879–81,**
     and the exemption's dollar amount in those years. Now only a *defensive* fact — R-7 gave Margaret a
     fee, not an exemption — but a reviewer will look it up. `MINOR`. *What I need back:* N.C. Code §§ on
     exemptions as amended 1873–1879, and Watson v. Merrill / Cole v. Berry for the federal rule. `OPEN` **R-16**.

14. **Inheritance and deed practice in Toe River / Cranberry country, 1820–1875.** R-6 makes Joshua the elder
     who inherited the improved farm and mortgaged it, while the younger brother keeps no land, and **R-15**
     means an antebellum transfer sat in Yancey (Burnsville, 1833–49) or Watauga (Boone, burned 1873) while a
     post-1861 mortgage sits in **Mitchell (`Bakersville`)**. `MINOR` for the fiction, `MAJOR` for the
     mortgage's date and the lienholder's identity — which is now the man the book turns on. *What I need
     back:* two or three probate/land transitions in Mitchell or Yancey showing which son received the improved
     acres, and whatever the mortgage instrument actually looked like at Bakersville (merchant's bond, bond for
     title, deed of trust). `OPEN` **R-14**.

21. **The epilogue's models (R-12).** Three things, each findable in a day: (i) a **western-NC agent's
     paragraph** in the Commissioner of Internal Revenue's annual report, 1881 or 1882 — I need the sentence
     rhythm of a man reporting seizures to men who can dismiss him; (ii) **one real county-history sentence**
     about enforcing the revenue law in the mountains, with its date wrong, from a county we might pick in
     Q-12; (iii) the **title and publisher's line** of the 1879–81 Redmond novelty, plus one Beadle title page
     for the layout (price line, series number, the words "A Ten-Cent Novel" or not). `MINOR` for the story,
     `MAJOR` for the last ten pages, because the ending is typography and typography is where a forger shows.
     *What I need back:* quotations or photographs, not summaries. `OPEN` **R-21**.

20. **How a day book became evidence** — see the long version in `docs/research-gaps-and-questions.md`
     (R-20). `MAJOR`: it is the hinge of the trial chapter under R-11, and the fix if unanswered is written
     there (demote exhibit to testimony).

19. **Could a discretionary informer's allowance be fixed and then go uncashed, and how was it drawn?**
     R-10 ends Matthew's arc with a Treasury order returned "person unknown," which is `INVENT` sitting on
     top of `LEAD` machinery (the 1872 repeal, the Commissioner's discretion, the Secretary's approval). What
     I need back: the warrant/order's actual route — was it payable at the local depositary, at the agency
     office, or only at Washington; was a name required at payment; and what a returned order was marked.
     `MINOR`, but it is the book's last word about what a betrayal was worth. `OPEN` **R-19**.

18. **The Commissioner of Internal Revenue's annual reports, 1876–1883, for the Western District of North
     Carolina** — whether the Department inquired into agents' conduct in these terms, on what paper, with
     what result, and whether an agent could be suspended pending such an inquiry. R-9 makes a Treasury
     complaint the antagonist's whole cost, so this is now the mechanism I have invented most confidently and
     verified least. The reports themselves are printed, serial, and (I believe) digitized by both GPO and
     Hathi — this should be a two-hour job, not a research project. `MAJOR`. *What I need back:* whether a
     revenue agent in 1881 was required to answer a written inquiry from the Commissioner, to whom the reply
     went, and what "closed without adverse finding" would actually have said; one example letterhead or
     form of address to copy. `OPEN` **R-18**.
17. **Documentary footing for R-8's child-giving** — guardianship and orphan dockets in the county court
     of sessions 1860–1885; a deed or estate settlement leaving stock or land to a nephew living in the
     household; and the cheapest test of all, an 1870 census line showing a boy in his uncle's household with
     his father listed nearby. `MINOR` for the plot, `MAJOR` for the author's note, because the arrangement
     is the book's silence and I do not want that silence to be a modern invention. See ask **R-17**.

Secondary items: Thav (Avery Co. Museum), a 17-year-old's 1879 diet, an 1870s Asheville lawyer's fees and circuit, and
the *Whiskey War in Alabama 1877–1885* (Bibb County) as structural comparison — including its "Regulator" revenge
killing in Feb 1879, which is the likeliest real source of the outline's "Whistlers."

## 5. `LEAD` → `USER` protocol

Every row in §3 and §4 is `LEAD` (secondary source or my reading) until it is confirmed from an archival
source, at which point the citation replaces the row's text. An invented object is `INVENT` and legal to
print **only if it is period-possible and carries no date claim**; the moment it carries a date, a law, or
a real person's act, it becomes a §3 row and needs a source. `tools/check.py` flags every printed year with
the note "needs a line here," so the ledger cannot fall behind the draft.

## 6. Language

Applied from `docs/bibles/vocabulary-tone-bible.md` and enforced by `tools/check.py` (BAN/FLAG/NOTE).
Two notes on the mechanism, so nobody is surprised twice:
- The lexicon is **read out of the bible file**, not hardcoded; editing §7 of that bible edits the linter.
- Bibles are excluded from the sweep by default (`--all` skips them; `--all --meta` checks them anyway),
  because a document that lists banned words in order to ban them is not a draft that used them.

## 7. Sensitivity

Same house standard as *The Bound Tree*:
- **Cherokee presence.** The cove's fields were cleared by people who were pushed out generations earlier.
  One line of *fact* — a townsite, a plum tree, a path too straight to be a cow trail — no mysticism, no
  speaking for, no relic-hunting by a white character.
- **Veteranhood without heroism.** **RULED Q-13 → R-16:** Joshua walked over State Line Gap into the **Union**
  army in summer **1862** and mustered out at **Knoxville in 1865** (**do not invent a company letter or
  regiment number** — Mitchell County's 84 Union enlistees served chiefly in the `13th Tennessee Cavalry (U.S.)`
  and `3rd NC Mounted Infantry (U.S.)`, which formally mustered 1863–64 after 1862 scout crossings `LEAD`);
  Jacob stayed on the mountain 1862–65 cutting/hauling around Cranberry Forge and lying out from Home Guard
  sweeps while keeping Caleb (R-8). The book's interest is what the war left in the drawer — a Knoxville
  discharge paper beside a mortgage receipt and an 1862 liquor tax — never the war itself. *(Corrected
  2026-10-26: this line previously listed Asa, Eudy and Frank, who are characters in* The Bound Tree*, not in
  this outline. Nothing in* REVENUE* may inherit a name from the sibling project without a line in §3 saying
  why.)*
- **Mountaineer speech without mockery.** No eye dialect, ever (`BAN` at the level of the whole project).
  Rhythm carries it: parataxis, refusal, concrete nouns, understatement.
- **Violence.** **One death per side, and the government's comes first** (R-10): Lish Councill, 15, shot
  behind Harper's barn in Act One by a numbered deputy, and the deputy killed in Act Two. Parrish's ambush is
  an attempted killing that the book refuses him as a martyrdom. Both real deaths are followed by
  *paperwork*, which is the actual horror of this system — and the boy's name being written correctly in a
  federal report is the closest thing in this book to justice.
- **Addiction is not a mood.** Parrish "drinks to blunt what he has to do" is a stage line; in prose it must
  cost something specific and dated (laudanum and whiskey are both period; the cost is the ledger, not the
  feel).

## 8. Re-sync after rulings R-7 … R-13 (2026-10-26)

**Why this section exists.** Several audit rows were written into working files during the R-7 → R-12 turns
but never landed in a commit, and a sandbox rollback restored the committed version — so the rows below are
re-stated here from canon rather than recovered from memory. **Housekeeping rule adopted at R-13: every
promotion ends with `git show --stat HEAD` compared against the list of files the ruling touched, and a
sentinel grep of one distinctive string per file.** Nothing is assumed applied.

| Item | Status | What the book may print |
|---|---|---|
| Jacob's sentence: the outline says "sentenced to three **terms**" in Act One and "two years" in the epilogue | **STORY FIXED by R-13; historical law `OPEN`** | The fictional sentence is two years and a fine, imposed **21 Apr 1879**; the story release is **21 Apr 1881**. Do not print "three terms," but do not present the sentence or release as a verified automatic legal consequence. The 1875 and 1878 printed provisions remain unreconciled; see `docs/statesville-land-claim-research.md`. |
| "Jacob has about a year left in prison" (outline, 1880–81) | **FIXED by R-13/R-21** | Release remains **21 Apr 1881**. On **21 Jan 1880**, fifteen calendar months remain; on **11 Dec 1880**, four months and ten days; on **31 Dec 1880**, **111 days**, under four months. Never repeat the former end-of-year calculation. |
| **Lish Councill**, fifteen, of North Fork, killed in the Act One raid (R-10, R-19) | `USER` / **RULED → R-19** | First name, age, and village are `INVENT` against the raid's real shape. The government's paper says **"a boy"** until Margaret forces Parrish to strike it and spell **`Elisha Councill`** in *E1* (his 1882 report to the Commissioner, R-12/R-19); the cove says **Lish**. The spelling mismatch is load-bearing (canon §10). One check worth doing: any coroner's or inquest file for a 1878–79 revenue killing in the county. |
| Margaret's freehold, privy examination, severance (R-7, **R-20**) | **RULED → R-20**, `LEAD` / `OPEN` | NC Constitution of 1868, Art. X §6 and N.C. Laws 1848–49, ch. 41 are leads on separate estates and leases. *Towles* concerns a married woman's land and an ineffective parol relinquishment; *Scott* concerns a defective conveyance and purchaser's claim. Neither decides federal forfeiture; *Scott*'s decision date and availability by the fictional hearing remain open. The provisional draft produces the deed and a limited record search, not proof of an exclusive copy or universal absence of an examination. *Dobbins* does not automatically decide these facts; *Stowell* is a later comparator. The planned `"the tract remains in contest"` is in the unwritten *E1*. |
| The cove's "marriage settlement" (R-7) | `INVENT`, and it must be **wrong** | If a document exists it must postdate 1868. If Margaret's counsel ever calls it a *dower*, that is the one legal error the book allows a mountain lawyer to make, and the record shows it was shown. |
| A real person's **acts** may not be fictionalized (R-9, R-11, R-13) | standing rule | **Judge Robert Paine Dick**: named in the docket, never given an invented word, no invented holding on his name — anything the court rules is attributed to "the court." **Commissioner Green B. Raum**: letterhead and citations only. **Lewis Redmond**: known facts used, none added (and the epilogue's correction is his real record, not his conviction). The killed deputy may **not** be named **Burns** (real 1874 WDNC killing on the Marshals Service roll: cite, do not reuse). |
| "the Whistlers" as the cove's name for itself | **RULED → R-14**, `INVENT` | Owned invention, **print-only**: the Bureau's papers, the county paper, the dime novel title page. The hollow never uses it, and the outline's own hedge (*"or some other name, though historians aren't entirely sure how organized they were"*) is the model — the book invents the **record** of a rumor, not a fact. The Bibb County, Alabama "Regulator" revenge killing of Feb 1879 is logged as the structural echo, not a source. No archive will settle this and none needs to. |
| Act One / Two chronology | **RULED → R-21** | Parrish arrives in autumn 1878; his smaller raids begin in winter; Jacob is arrested **4 Mar 1879** and convicted **21 Apr**. The accepted fictional sequence places the written name and Johnson City beating in Nov 1879, Harper's fire **17 Nov 1879**, and the deputy's death **22 Jan 1880**. These dates are story choices, not historical findings; procedural research remains open. |
| "twenty-three states had similar laws" (outline) | `UNSOURCED` | Either verified state by state or cut. Not load-bearing. |
| County jurisdiction for Cranberry / Elk Park (Q-12 → **R-15**) | **RULED → R-15**, `LEAD` | In **1878–1881**, Cranberry and Elk Park sit in **`Cranberry Township, Mitchell County`** (seat **Bakersville**, est. 1868; Mitchell formed **16 Feb 1861** from Yancey, Watauga, Caldwell, Burke, and McDowell; 1880 Cranberry Twp pop. **1,174** incl. Elk Park village). **Not Burke County** on the 1878 docket: this ground was **Burke** 1777–1833 (Morganton; records burned **Apr 1865**), **Yancey** 1833–49 (Burnsville), **Watauga** 1849–16 Feb 1861 (Boone; deed books burned **23 Mar 1873**), **Mitchell** 1861–23 Feb 1911 (Bakersville), and **Avery** from **23 Feb 1911** (`BAN`). Burke and Watauga belong on older grants/deeds in Margaret's box. The burned courthouses do not establish that her copy is the sole survivor. |
| Period status of **Cranberry Forge**, **Elk Park**, and **Newland** (R-15) | `LEAD` / `BAN` | Post office is **Cranberry Forge** until **24 Apr 1884** (speech may say "Cranberry" or "the Forge"; **no** company hotel, company housing rows, or scrip before July 1882). **Elk Park** in 1878–81 is an unincorporated border clearing 1 mi north of the Forge (no depot until June 1882, no PO until **May 1883**, no town charter until **1885**). **Newland** is `BAN` (named 1911–12; in 1878 say **Old Fields of Toe**). |
| War split & muster-date guard (Q-13 → **R-16**) | **RULED → R-16**, `LEAD` | Northern Mitchell County was strongly Unionist (`LEAD`, Hardy/Garren: 84 Union / 771 Confederate countywide, concentrated along the TN line in the `13th TN Cavalry (U.S.)` and `3rd NC Mounted Infantry (U.S.)`, mustered out at **Knoxville, Aug–Sept 1865**). Because formal muster dates for those two regiments fall in 1863–64 after 1862 scout/pilot crossings, **keep Joshua's unit unnamed on the page** ("over the line in sixty-two, discharged at Knoxville in sixty-five"); Jacob stayed on the mountain 1862–65 dodging Home Guard sweeps and raising Caleb. Never state aloud that the July 1, 1862 spirits tax funded Joshua's own army — let the 1865 discharge paper in the drawer do the work. |
| Reconstruction & 1868 paper in the cove (Q-13 → **R-16**) | **RULED → R-16**, `LEAD` | Admitted **only as paperwork**: the **1868 NC Constitution** is simultaneously the regime of `Cranberry Township` tax rolls / delinquent-land tax sales and the `Art. X §6` clause protecting Margaret's separate estate (R-7). **Excluded:** Klan raids (historically Rutherford/McDowell/Polk, not Cranberry Twp), party stump speeches, and the noun "Reconstruction" in dialogue. Demographic baseline: Mitchell County's 1862 tax list counted **65 enslaved persons** countywide (`LEAD`, Hardy); real freedpeople landowners Peter and Charity Hardin held Mitchell County deeds and kept the Cranberry Forge post office — logged here for accuracy, never voiced or fictionalized. |
| `blockader` vs. `moonshiner` register split (Q-14 → **R-17**) | **RULED → R-17**, `LEAD` | Four-way register: (1) Brennans at their own tub use work-verbs (*making*, *running*, *a run*, *the whiskey*); (2) mountain and county-town speech naming the trade or untaxed liquor says **`blockader` / `blockading` / `blockade whiskey`** (`LEAD`: Kephart ch. VI; Dan Pierce — wartime blockade carryover, never explained on the page); (3) Parrish and Bureau filings say *illicit distiller* / *untaxed spirits*; (4) **`moonshiner` and `moonshine` appear in outside print only** (newspapers, *E2*, *E3*), `FLAG`-checked on every hit. |
| Bakersville geography, sheet mica, & Chs. 3–4 printed years (Chs. 3–4) | `VERIFIED` / `LEAD` | **Bakersville** on **Cane Creek** (~1 ft deep, 16 ft wide, tributary of North Toe River) made permanent county seat **1868** (**1868 brick Mitchell County Courthouse**, rough plank walk on **Water Street**, inc. **1870**, PO **1874**; Mitchell County Historical Society). **Clarissa / Sink Hole / Hawk** pits in Mitchell County led U.S. sheet-mica mining **1868–1880** (`Heap & Clapp`, packed in pine crates bound with nailed hoop-iron and hauled by ox-wagon to **Marion station** — opened **1870**, whereas **Old Fort / Henry Station** 13 mi west was the WNCRR end-of-track railhead from **1873 to Oct 1880**). **Dr. John James Mott** served as **Collector of Internal Revenue, 6th District NC, at Statesville (1872–1882)** (`ncpedia.org`, named on paper/reference only, never voiced). Printed family/property years in Chs. 1–4: **`1848`** (`forty-eight`, Joshua's father set mill frame & granite bedstone), **`1865`** (`August, eighteen sixty-five`, Knoxville U.S. Army discharge; banded French quartz buhrstone runner hung after `sixty-five`), **`1866`–`1869`** (stitched foolscap keeping-money sheet, **Caleb Clue #1**; `sixty-nine` flood dam rebuild for `$400` mortgage), **`1872`** (moieties & informers' shares repealed **1 Aug 1872**), **`1876`** (Supervisors abolished **15 Aug 1876**, `19 Stat. 152`). |
| NW North Carolina cove-stream flora (`alders` & `cypress` guard) | `VERIFIED` | In Mitchell/Avery/Watauga Counties, **green alder (*Alnus viridis* subsp. *crispa*)** occurs **only above ~5,000 ft on the grassy/shrub balds of Roan Mountain**, while **tag/smooth alder (*Alnus serrulata*)** is a sun-loving shrub of open flat bogs, wet meadows, and lower (< ~3,000 ft) open river margins (Weakley's *Flora*; NCSU Extension; NC Natural Heritage). **Bald cypress (*Taxodium distichum*)** is strictly a Coastal Plain swamp tree and never used by mountain coopers for mash tubs (use **white oak**, **yellow poplar**, or **chestnut** staves). Do **not** place "stands of alders" along steep, shaded 3,300–3,800-ft cove branches; use **rhododendron ("laurel")**, **eastern hemlock**, **yellow/sweet birch**, **spicebush**, and **creek willow** in cleared sunny ditches. |
| Act One Historical-Plausibility Audit locks (`1878–1879`) | `MIXED` | (1) **Lunar calendar:** Full Hunter's Moon fell **Fri 11 Oct 1878 at 10:07 a.m.**; Thu night **10 Oct 1878** (`Ch. 3`) rode home under a `99.5%` Hunter's Moon rising over the eastern Blue Ridge, blocked only under overhanging Cranberry/Elk Cove hemlocks. (2) **Chapter 1 batch reckoning:** about `20` physical gallons near 100 proof from `16` bushels is an `INVENT` estimate, **not a verified historical yield**; the bead is approximate. See the Chapter 1 corn-and-proof note. (3) **Specie Resumption (`18 Stat. 296`):** Greenbacks stood redeemable at par in gold coin starting **1–2 Jan 1879** (`Ch. 6`). (4) **Pre-1883 timekeeping:** Local mountain clocks kept sun-time off a chiseled **south sill noon-mark** (`Ch. 1`), ~8 minutes behind **Statesville / R&D Railroad pocket-watch time** (`Ch. 7`; Standard Time zones postdate **18 Nov 1883**). (5) **Hardware, trapping, & Gate 1 bond correction:** Blued `Winchester M1873` Saddle Ring Carbines carry an **iron butt-plate with sliding brass cleaning-rod trap** (`Ch. 3`); `Tower / Adams` 1870s ratchet handcuffs are **chain-linked** (`Ch. 8`); winter muskrat pelts are **case-skinned flesh-out on shingle boards**, feet/tails off (`Ch. 6`); the former **`$250` land-claim cost-bond and two-freeholder demand** was superseded by Gate 1 and must not be treated as verified; Chapter 8 now carries the land-only notice. Exact local form remains open. |

## 9. Act Two Gate 1 — Federal land claim, costs security, and copper disposition (2026-10-29)

Verified at the statutory and general-procedure level. R.S. §3281 carries the 1868 Act §44 land-forfeiture provision. The forfeiture reaches premises used in connection with the distillery to facilitate the business. United States v. Certain Piece of Land, 25 F. Cas. 366 (D. Cal. 1870), excludes neighboring acreage based only on contiguity and common ownership. The government may describe a larger tract in its libel, but that does not establish that every acre is forfeitable.

Procedure is in rem, but not thereby admiralty. United States v. Distillery, 25 F. Cas. 866 (D. Del. 1870), reports an in-rem libel/information, claimant answer, jury verdict, and condemnation. United States v. Twenty Packages of Distilled Spirits, 28 F. Cas. 280 (D. Mass. 1878), expressly says ordinary internal-revenue forfeitures are at common law and governed by common-law practice. Dobbins' Distillery v. United States, 96 U.S. 395, describes seizure, information, marshal-issued and served monition, claimant appearance, and jury process. These examples establish general procedure, not a 1879 W.D.N.C. local rule or bond.

Keep the bonds separate. R.S. §3460's $250 cost bond belongs to its low-value seized-goods process (appraised value $500 or less, with sureties approved by the collector or deputy); newspaper notice runs for three weeks, and claim/bond is due within 30 days after first publication. It does not establish a §44 land bond, two sureties, or freeholder qualifications. Sections 3459 and 3331 concern different return/release bonds. Admiralty cost-security cases, United States v. Ames, 99 U.S. 35, and The Blanche Page, 3 F. Cas. 664, do not establish security for this common-law revenue land proceeding.

Copper and apparatus. Section 3331 does not let Jacob release his unbonded 80-gallon still before judgment: the statutory route is limited to a bonded distillery meeting the 150-proof-gallon capacity and dependent-livestock conditions and requires full-appraised-value security. The earlier text of §3332 provides for destruction of covered apparatus after a forfeiture judgment; the materials, rather than an intact usable still, are then disposed of as other forfeited property. **Correction:** The Act of March 1, 1879, ch. 125, §5, added a separate, conditional seizure-time destruction provision to §3332; see the raid-destruction finding below. Section 3460 could govern a separate personalty claim only if the property is within its scope and appraised at $500 or less. No project source establishes that appraisal.

Still open. No specific W.D.N.C. 1879 rule requiring a land claimant's cost bond or two freeholder sureties has been found. No local docket or reported case establishes that copper could be sold during the April term while Margaret's land interest remained contested. The author has ruled for separate proceedings: a §44 land claim and a separate §3460 goods claim only if the property qualifies and is appraised at $500 or less. This author-selected structure is not verified local practice; Chapter 8 now carries a land-only notice; its exact local form and any independent land-security practice remain unverified. Keep the sale conditional.

Cross-gate note for Gate 3. The author has chosen to keep the six tubs' destruction. The older post-judgment provision alone does not explain raid-time destruction, but the March 1, 1879 amendment identified below supplies a separate statutory route, subject to conditions not established in the scene. The story choice does not decide whether the act was lawful or deliberately unlawful.

### Raid-destruction research lead

**Correction to the earlier research:** The [Act of March 1, 1879, ch. 125, §5](https://www.govinfo.gov/content/pkg/STATUTE-20/pdf/STATUTE-20-Pg327-2.pdf), approved three days before the fictional March 4 raid, expressly adds seizure-time destruction language to R.S. §3332. It names a “mash-tub” and “fermenting-tub” among the covered apparatus. For a seizure involving forfeiture, it describes an apparatus with a **producing capacity under 150 gallons per day**, **value under $500**, and removal to safe storage **impracticable**. It authorizes the seizing officer to destroy it only enough to prevent its use in distilling. Destruction is to be witnessed by at least one credible witness, and the witness and officer are to make a sworn report to the Commissioner setting out specified grounds, valuations, knowledge, and reasons. The provision also addresses reimbursement and wrongful destruction. These are statutory conditions, not findings that the fictional raid met them.

**Fit to the scene remains open.** The eighty gallons on the page are the kettle's volume, not its daily producing capacity. Neither value nor the practicability of removing the separate wooden tubs is established. A packhorse carries the copper and worm away; that fact alone neither proves nor disproves whether the separate tubs could be moved. Margaret hears the axes from outside; the text does not establish who witnessed the destruction or whether the required sworn report was later made. Parrish's brief field note as shown records seizure, not a witnessed sworn destruction report. The amendment does not specify a later commencement; under the general rule stated in [*Matthews v. Zane*, 20 U.S. 164 (1822)](https://supreme.justia.com/cases/federal/us/20/164/), it would ordinarily take effect on approval, three days before the raid. That legal timing is different from whether news or instructions had reached these particular officers; neither their notice nor any implementing directions are verified. Do not add an invented report or treat silence about one as proof it was never made. The amendment does not itself establish authority to burn Harper's barn or its stored kegs in November.

**Communication lead, not local notice:** A search-indexed OCR extract from a *Philadelphia Inquirer* page catalogued as [March 3, 1879](https://www.newspapers.com/newspage/167876841/) says the internal-revenue bill had been signed, discussing its tobacco provisions. Its OCR header gives an inconsistent date, so check the facsimile before relying on it. Even if confirmed, that item would show national reporting of the bill's approval, not that the destruction provision or instructions reached Parrish's field party by March 4. The act gives later dates for particular other provisions, including tobacco, but none for the §3332 amendment; no implementing direction or local communication has been verified.

**Practice lead:** The Commissioner's May 1, 1879 communication, transmitted with the [Treasury Secretary's letter to the Senate](https://www.govinfo.gov/content/pkg/SERIALSET-01869_00_00-024-0023-0000/pdf/SERIALSET-01869_00_00-024-0023-0000.pdf), summarizes a February 13 report from Revenue Agent Kellogg. It quotes him claiming that he had “destroyed their stills” in Montgomery County, North Carolina. His reported action predates the amendment and does not itself establish legal authorization, what equipment was destroyed, or Western District practice.

Sources: Revised Statutes (1874), §§3281, 3331–3332, 3450, 3458–3460, https://archive.org/stream/revisedstatutes01statgoog/revisedstatutes01statgoog_djvu.txt; Act of 20 July 1868, ch. 186, §44, 15 Stat. 125, https://www.govinfo.gov/content/pkg/STATUTE-15/pdf/STATUTE-15-Pg125-2.pdf; Certain Piece of Land, 25 F. Cas. 366, https://www.courtlistener.com/opinion/8658570/united-states-v-certain-piece-of-land/; Distillery, 25 F. Cas. 866, https://www.courtlistener.com/opinion/8658697/united-states-v-distillery/; Twenty Packages, 28 F. Cas. 280, https://www.courtlistener.com/opinion/8703831/united-states-v-twenty-packages-of-distilled-spirits/; Dobbins' Distillery, 96 U.S. 395, https://supreme.justia.com/cases/federal/us/96/395/; Ames, 99 U.S. 35, https://www.law.cornell.edu/supremecourt/text/99/35; The Blanche Page, 3 F. Cas. 664, https://law.resource.org/pub/us/case/reporter/F.Cas/0003.f.cas/0003.f.cas.0664.html.

## 10. Act Two Gate 2 — Tyler's books, process, and Parcel A (2026-10-29)

January 1879: summons through the collector. The ledger event on 18 January predates the amendments approved 1 March 1879. The enacted Act of 15 August 1876, ch. 287, 19 Stat. 152, abolished supervisors, placed their §3163 transfer/suspension powers with the Commissioner, and vested their other §3163 powers and duties in collectors within their districts. (The Senate debate discussed an agent-transfer proposal; the enacted text instead names collectors.) This supports a collector-channel summons, not an agent's unilateral summons or seizure. In re Meador, 16 F. Cas. 1294 (N.D. Ga. 1869), construes the earlier supervisor summons and supports application to a judge or commissioner for attachment after noncompliance; it does not establish forced removal by an agent. The 1879 Internal-Revenue Manual, p. 8, likewise directs an agent to apply to the proper collector to summon a person to testify or produce books and papers. These sources do not establish a ten-day statutory custody period, return receipt, or formal protest.

After 1 March 1879: a narrower statutory basis. The Act of 1 March 1879, ch. 125, §§2–3, rewrote R.S. §3163 and amended §§3152 and 3173. The rewritten §3163 states general enforcement/reporting duties for collectors and agents but no general book-summons power. Amended §3152 gives agents the entry/examination powers specified in §§3177, 3277, 3286, and 3318; it is not a general power to seize a merchant's ledger. Amended §3173 lets a collector summon a taxpayer, a custodian of relevant books, or another person to produce books and testify when required returns are omitted, refused, false/fraudulent, or understated/undervalued. The broad statutory footing for the 4 March re-impoundment in a forfeiture-only inquiry is unresolved; no authority found verifies a U.S. Commissioner's subpoena for these facts.

Book evidence and protest. N.C. Gen. Stat. §§8-42–8-44 descend from narrow state procedures for specified contract claims or setoffs for goods sold or work done. They do not establish an evidence rule for a merchant's ledger in this federal in-rem forfeiture, the independent admissibility of a clerk-certified selection, or an agent's authority to certify selected entries. No direct source found for temporary custody/return, a formal ledger protest, or the legal effect of the omitted Folio 114. Keep the accepted physical taking and Tyler's protest as story facts under R-22; do not say that an extract alone proves the book's completeness or that the missing folio proves fraud.

Parcel A: connected use, not mere adjacency. R.S. §3281 carries the 1868 Act §44 land-forfeiture language. United States v. Certain Piece of Land, 25 F. Cas. 366 (D. Cal. 1870), rejects forfeiture based only on common ownership and contiguity, while allowing a tract actually used in connection with the distillery to facilitate the business. United States v. Distillery, 25 F. Cas. 854 (C.C.S.D.N.Y. 1873; reversed for a new trial), interprets the §44 ingress/egress clause to reach an owner's interest in premises used as a way to or from a distillery when the owner knowingly permitted that use. A road or access segment may therefore support a focused claim on proof of use and knowledge; it does not automatically sweep in the whole neighboring parcel, mill, or water race. Dobbins' Distillery, 96 U.S. 395 (1877), describes the general sequence of executive seizure, an in-rem information, and marshal-served process of monition. It does not establish the exact W.D.N.C. procedure to amend a pending libel to add Parcel A. United States v. Stowell, 133 U.S. 1 (1890), is later law and unavailable to an 1879 character.

Still open. Author ruling R-22 (2026-11-02) selects a collector-channel summons and a dated receipt; any ten-day interval is fictional, not a statutory term. This choice does not verify the receipt's historical form, temporary-custody authority, or exact W.D.N.C. practice. Temporary custody and return, the protest's legal status, copying and certification, authentication/admissibility, the March re-impoundment, a qualifying §3173 return trigger, exact W.D.N.C. practice, and amendment of the land libel remain unresolved. The accepted story events are not reopened by this research update.

Sources: Act of 15 Aug. 1876, ch. 287, 19 Stat. 152 (https://www.govinfo.gov/content/pkg/STATUTE-19/pdf/STATUTE-19-Pg143.pdf); Act of 1 Mar. 1879, ch. 125, §§2–3, 20 Stat. 327–29 (https://www.govinfo.gov/content/pkg/STATUTE-20/pdf/STATUTE-20-Pg327-2.pdf); 1879 Internal-Revenue Manual, p. 8 (https://books.google.com/books?id=WSMOAAAAYAAJ&pg=PA8); In re Meador, 16 F. Cas. 1294 (https://www.courtlistener.com/opinion/8654660/in-re-meador/); N.C. Gen. Stat. ch. 8, art. 4 (https://www.ncleg.gov/EnactedLegislation/Statutes/HTML/ByArticle/Chapter_8/Article_4.html); Certain Piece of Land, 25 F. Cas. 366 (https://www.courtlistener.com/opinion/8658570/united-states-v-certain-piece-of-land/); United States v. Distillery, 25 F. Cas. 854 (https://www.courtlistener.com/opinion/8658695/united-states-v-distillery/); Dobbins' Distillery, 96 U.S. 395 (https://supreme.justia.com/cases/federal/us/96/395/); Stowell, 133 U.S. 1 (https://supreme.justia.com/cases/federal/us/133/1/).

## Chapter 1: corn, whiskey, and proof (2026-10-29)

**Decision and limit.** Preserve the existing Chapter 1 stakes as one fictional, batch-specific
expectation: **16 bushels → about 20 physical gallons near 100 proof**. That implies about **1.25
physical gallons per bushel**, but neither that yield nor an exact proof is verified for an 1878
western-NC mountain pot still. Do not present it as a rule of “pre-sugar pot-still physics.” The
former beat-sheet claim, eight bushels → 20 *proof* gallons, was incompatible with the manuscript;
it also treated a source's unspecified-strength gallons as proof gallons.

**What the evidence does and does not say:**

- Samuel McHarry, *The Practical Distiller* (1809), [§I art. VI and §III arts. VI–VII](https://www.gutenberg.org/files/21252/21252-h/21252-h.htm),
  reports yields varying with grain, yeast, weather, and practice; he describes very poor yields from
  bad yeast and cautions that all-corn mashing can be unproductive in warm weather. He also claims
  much higher yields under good conditions. This is early Pennsylvania advice, not a measured 1878
  cove batch, and its figures cannot establish Jacob's proof-gallon yield. His all-corn example mixes
  1½ bushels with about 40 gallons of water in one hogshead before other additions; it is not a
  timetable or exact recipe for this still.
- The [Blue Ridge Institute & Museum](https://www.ferrum.edu/brim/exhibits/moonshine-blue-ridge-style/)
  describes three bushels of corn producing about two gallons of “alcohol” in its discussion of
  historic small farm stills. It does not define the strength; do not turn this into proof gallons.
  A [western-NC retrospective](https://www.blueridgenow.com/story/news/2016/01/10/in-the-still-of-the-night-moonshine-flourished/64609156007/)
  gives an average of 2.5 gallons per bushel, but does not specify proof or an exact 1878 process.
  Neither source verifies the fictional batch or establishes a universal rate.
- In [*United States v. Ferrary*, 93 U.S. 625 (1876)](https://supreme.justia.com/cases/federal/us/93/625/),
  a licensed Tennessee distillery was surveyed at three gallons per bushel; the Commissioner mentioned
  3.5 for direct steam. These were **official capacity estimates**, not measured output from Jacob's
  equipment, and do not establish his rate.
- The [Dictionary of American Regional English](https://dare.wisc.edu/words/quarterly-updates/quarterly-update-3/bead-n/)
  quotes an 1853 description of testing the bead and notes that an additive could make weak whiskey
  bead like stronger liquor. It supports the practice, not an exact hydrometer reading. Jacob's
  judgment is therefore “near a hundred proof,” not a measured 100.
- [TTB's historical rate table](https://www.ttb.gov/taxes/tax-audit/historical-tax-rates) gives **90¢
  per proof gallon** from 3 March 1875 through 27 August 1894. The [Act of 3 March 1875, ch. 127 §1
  (18 Stat. 339)](https://en.wikisource.org/wiki/Page:United_States_Statutes_at_Large_Volume_18_Part_3.djvu/369)
  specifies 90¢ per proof gallon, **or wine gallon when below proof**. The [Act of 20 July 1868, §§1–2](https://www.govinfo.gov/content/pkg/STATUTE-15/pdf/STATUTE-15-Pg125-2.pdf)
  defines proof spirit at 60°F and distinguishes proof gallons from physical or wine gallons. Its
  printed 50¢ rate is **not** the 1878 rate. [*Collector v. Beggs*, 84 U.S. 182 (1872)](https://supreme.justia.com/cases/federal/us/84/182/)
  discusses wine/proof-gallon reporting and official capacity assessments, which are not a direct
  measurement of this unregistered still.

**Checkable story arithmetic:** `16 × 25¢ = $4` corn at the stated market price; `4 physical gallons
× 62.5¢ = $2.50` in store trade: $2.31 in goods and 19¢ left on account; `20 × 62.5¢ = $12.50` projected gross trade, **not
cash or profit**. If all 20 physical gallons were exactly 100 proof, they would be 20 proof gallons,
and `20 × 90¢ = $18` would be the simple excise comparison. The batch is only expected, its proof
is not instrument-measured, and other legal rules, charges, and production costs are not calculated.
Do not call $18 the actual liability or assume 2.5 gallons of unstated proof are 2.5 proof gallons.

**Scene mechanics.** Eight bushels have already been stripped to singlings; only the remainder is
still in mash tubs. Without condenser water, running vapor can be lost or catch fire; drawing the
fire avoids continuing that loss but delays the unrun mash. The 80-gallon kettle takes another charge
at night, not all eight remaining bushels in one charge. The scene does not claim the entire batch is
finished overnight. The next-morning eight bushels brought to Joshua's mill are a separate lot, less
the bread and mill toll, not part of the earlier sixteen.

## Chapter 9: term and fictional particulars (2026-10-29)

- **1864 — fictional account entry.** Tyler's older day book charges Joshua's account for Caleb's
  shoes while Joshua is away at war. The charge is an invented story detail; it does not place Joshua
  at the store and does not identify Caleb's parentage on the page.
- **1879 — scheduled term and invented proceedings.** The 1872 statute scheduled regular Statesville
  terms for the third Monday in April, which was April 21. No Statesville minute book or criminal case
  file for the day has been inspected. Jacob's witnesses, two-year sentence and unspecified fine,
  lawyer, and courtroom logistics are fiction; historical sentence provisions, counsel arrangements,
  and the treatment and custody of Tyler's books remain open. No words or actions are attributed to
  the real Judge Dick. See [the research checkpoint](statesville-land-claim-research.md).
- **Claim and sale.** Margaret leaves a statement with a clerk, without an established completed filing
  or receipt. The author permits inventing the small filing detail; it remains separate from Jacob's
  criminal case and is not proof of a local rule. No apparatus sale occurs in the draft. Drive Gate 1
  identifies destruction after judgment of covered unbonded apparatus; sale of materials remains open.
- **Money.** The two-dollar-and-forty-cent Forge order and the travel budget are fictional character
  estimates, not verified market, lodging, or feed prices. Joshua's remaining quarter and three pennies
  are his own coins; Chapter 9 does not state Margaret's balance. Chapter 11 supplies her 35¢ return
  and $1.15 contribution as fictional story accounting, not a recovered historical price.

## Chapter 10: fictional particulars and continuity (2026-11-03)

- **April 26, 1879 — coarse mill toll.** The two already-weighed sacks each contain two bushels.
  At the story's 56 pounds per bushel, four bushels are 224 pounds; four four-pound toll scoops
  total 16 pounds, leaving 208 pounds of chop, 104 pounds per sack. The one-fourteenth toll is
  consistent with the public-mill rule cited above; Joshua does not weigh the sacks again.
- **Planting, summer, and harvest.** The neighbors, the delayed meal delivery, particular weather,
  wagon delays, storage choice, and Tom Burleson's wage work and possible board wagon to Johnson City
  are invented events. The line crew and the wagon are separate work. The draft does not assign a
  railroad grade schedule or depict a train. Harper's temporary permission is a story choice, not a
  conclusion about a specific forfeiture or lawful authority.
- **November 10, 1879 — fictional account.** Two $5 notes plus sixteen 50¢ pieces make $18;
  against $24 interest, $6 remains, with the $400 principal unchanged. The fictional October
  quotation is six bushels of meal at 40¢, or $2.40; fifteen bushels at that same quotation would
  be $6. The quotation is not a verified local price. Partial payment does not itself establish
  foreclosure, a lien, or the terms of the fictional instrument.
- **November 11, 1879 — boundary.** The visitors say they are measuring Margaret's tract for
  the pending land case. Their identity, instructions, and any right to enter or survey remain
  for the next scene and the open historical research; no final adjudication is implied. Joshua's
  parcel has not been added to that case. The draft stops before the stake is driven.

## Chapter 11: boundary, household, and letter (2026-11-03)

- **November 11–12, 1879 — fictional boundary work.** Buchanan, Gray, the paper from Parrish,
  their copy, the oak/stump/creek description, and the visit are story inventions. Margaret allows
  a stake beside the shared stone and voluntarily shows her title papers; she refuses to lend an
  original or sign the copy. Neither the scene nor the description verifies anyone's authority to
  enter, compel a survey, require a deed or copy, retain an original, or decide a contested boundary.
  No filing receipt or land judgment has appeared. The land claim remains separate from Jacob's
  criminal case. This continues the open Statesville legal gates, not a newly verified local practice.
- **Chain and pin — `LEAD` for period mechanics.** The [Science Museum's 1857–65 Gunter-type
  chain](https://collection.sciencemuseumgroup.org.uk/objects/co52806/gunter-type-measuring-chain)
  has 100 links, a 66-foot total length, and brass tellers at ten-link intervals; the collection
  says such chains were used in the United States. The [Smithsonian's chain](https://americanhistory.si.edu/es/collections/object/nmah_1762488)
  likewise has iron links and brass tags. The [Rushden historical survey guide](https://www.rushdenheartsandsoles.co.uk/land/gunterchain.html)
  describes advancing a chain and using iron arrows; it is guidance about the tool, not evidence of
  the fictional crew's method, their authority, or a completed accurate plat in this case.
- **Household stores — `LEAD` beyond the local evidence.** [Colonial Williamsburg's historical
  storage study](https://research.colonialwilliamsburg.org/DigitalLibrary/view/index.cfm?doc=ResearchReports%5CRR0064.xml&highlight=)
  summarizes older published instructions for keeping turnips in layers of dry sand; a
  [Vermont Historical Society study](https://vermonthistory.org/journal/misc/VermontsStoneChambers3.pdf)
  discusses nineteenth-century root storage, sand, and cold cellars. A [Pennsylvania Dutch food
  history](https://padutchcompanion.com/2020/10/13/sauerkraut/) quotes an 1819 recipe using a board
  and weight on salted cabbage, and a later account of brine over the cabbage. These support the
  general practices, not proof that this particular mountain household used them. The stores,
  their quantities, the cart, the proposed barter, and November's household work are invented.
- **Travel accounting — `INVENT`.** From her own $2, Margaret left Caleb 50¢, took $1.50 on the
  trip, spent $1.15, and brought a quarter and dime back: `50¢ + $1.15 + 35¢ = $2`. Chapter 9
  stated Joshua's 28¢ remaining separately, but their costs were combined; do not derive total trip
  expenditure from his balance alone. These fictional outlays are not verified 1879 lodging or feed
  rates and do not make his mortgage hers.
- **November 12 letter — general postal facts, invented cover.** The [National Postal Museum's
  rate table](https://postalmuseum.si.edu/us-domestic-letter-rates) gives **3¢ per half ounce** for
  domestic letters in 1863–83. Its [1879–81 issue history](https://postalmuseum.si.edu/exhibition/about-us-stamps-classic-period-1847-1893-american-bank-note-company-1879-1893/large-bank)
  identifies a three-cent Washington used for the domestic rate; the [1881–82 issue comparison](https://postalmuseum.si.edu/exhibition/about-us-stamps-classic-period-1847-1893-american-bank-note-company-1879-1893/re-engraved)
  distinguishes its blue-green printing from the green of the 1879 issue. [Watauga Association's
  Johnson City history](https://wagsnetn.org/member-log-in-2/members-only-2/johnson-city/) dates the
  post-office name to 1870; the [Mitchell County postmark catalog](https://www.ncpostalhistory.com/wp-content/uploads/2023/05/PostmarkCatalog_mitchell_county-20230517.pdf)
  identifies the local office as **Cranberry Forge** in 1879, before the 1884 change to Cranberry.
  The letter's individual words, lightweight envelope, cancellation, absence of return address, and
  its private handoff through Tyler and Thomas are fiction. No exact 1879 Johnson City impression,
  official mail route, speed, delivery schedule, or prison-correspondence practice is established.
- **November 17 — story date.** November 11 was a Tuesday, November 12 a Wednesday, and the next
  Monday was November 17. Thomas arranges a cloth-for-seed-or-meal exchange for that Monday; Margaret
  has not yet chosen between the two. Matthew's letter gives no employer, useful return address,
  confession, or Treasury payment. Chapter 11 ends with Caleb's hand still out and Joshua at the
  gate; Margaret's refusal occurs at the beginning of Chapter 12.

## Chapter 12: fictional rumor, work, and journey setup (2026-11-03)

- **November 12–13, 1879 — story dates and knowledge.** Wednesday follows directly from the
  Chapter 11 letter; Thursday is the morning on which Caleb calls for riders. Obie Vance, the
  repeated rumor, Tom Burleson's stranger and wagon job, the visit to his family, and Joshua's
  written-and-erased disclosure are invented events. Thomas Harper's return of the mule is established
  in Chapter 11; the mule alone is not proof of the store encounter Joshua witnessed in Chapter 7.
  Joshua first offers firsthand testimony that Tom did not give the day. No one fires Elihu's gun.
  The line crew is unrelated to the revenue inquiry.
- **Johnson City — `INVENT`, not a historical business.** Tom reports an actual October trip
  with boards and gives a last-known stable near a wheelwright and trough. Their locations,
  the work, missing gate board, and Matthew's presence are fictional; no named employer,
  exact street, 1879 establishment, wage, lodging, travel timetable, or present location is
  asserted as historical fact. Tom says he told Matthew about Jacob's sentence and Lish's death,
  then promised not to tell anyone he had seen him. He breaks that promise under pressure at his
  father's door. Matthew's letter has no writing date; its relationship to that meeting is unknown.
  The trip is a lead rather than a guarantee. Chapter 13 must research any more specific town
  employment or period detail it adds.
- **Open handoff.** Caleb uses Matthew's bay mule and says he will return it for Margaret's
  Monday exchange. Rafe, Boone, and Larkin agree separately to ride; Joshua takes his bridle.
  Harper expects Joshua and his mare to move the two kegs Thursday morning. Caleb offers to
  send word of the delay but no messenger is selected in Chapter 12. At that chapter’s end the
  journey has not begun. Two days each way remain the approved story allowance; see the provisional
  Chapter 13 draft below.


## Chapter 13: Johnson City, travel, and medical care — provisional research

This is a historical-fiction plausibility check, not evidence of a particular Johnson City physician,
price, employer, or event; Chapters 9–13, including this chapter and the Chapter 12 handoff, have been
reviewed and primarily approved by the author; historical and legal research remains open.

- **Calendar and road — `INVENT` / context, not a documented trip.** November 13–17, 1879 were
  Thursday through Monday. The story sends the five riders out Thursday and Friday, sets the
  confrontation and initial care Friday, keeps them for Saturday's follow-up, and brings them home
  over Sunday and Monday. The roughly 34-mile cove-to-Johnson City distance is a fictional working
  estimate, not a surveyed route. A [western North Carolina road history](https://www.blueridgenow.com/story/news/2021/09/12/nc-mountains-roads-passages-evolving-routes/5747337001/)
  gives a retrospective general horseback pace up to about 20 miles per day; it does not establish
  these animals' speed, the road's condition, a specific gap, or an 1879 timetable. The farmers,
  sheds, overnight stops, feed, and payments are fictional. Joshua fails to send Harper word; the
  obligation to move the two kegs is carried forward, not silently discharged.
- **Town and work — `LEAD` / `INVENT`.** [ETSU's Archives of Appalachia](https://archives.etsu.edu/agents/corporate_entities/95)
  describes Johnson City's earlier depot and 1869 incorporation. Its account of the 1879 charter
  differs from some local chronologies, so the chapter makes no municipal claim. The [ETSU-hosted
  local history](https://faculty.etsu.edu/gardnerr/Johnson-City/Johnson-City-History-Yee-Haw-2017.pdf)
  describes a hotel in 1871 and an early-1870s saddle/harness shop. These are context for ordinary
  town and horse commerce, not proof of the fictional stable, wheelwright, board yard, employer,
  room, worker, wages, or their locations. The stableman's redirect develops Tom's last-known October
  lead; it does not turn the letter into a current address. An older railway already existed in town:
  no train or locomotive appears in the scene by authorial constraint, not because none existed.
- **Fractures — period medical writing, not present-day advice.** Frank Hastings Hamilton's American
  [*Practical Treatise on Fractures and Dislocations* (1860), pp. 175–77](https://collections.nlm.nih.gov/ocr/nlm:nlmuid-36110820R-bk),
  discusses diagnostic uncertainty, pain, breathing and possible internal injury, and describes a band
  and adhesive straps while expressing reservations about them in some cases. His pp. 273–74 include
  a padded forearm splint, sling, and repeated examinations in a wrist-fracture case. Berkeley Hill's
  English [*Essentials of Bandaging* (2nd ed., 1869), pp. 36–37 and 43–44](https://www.gutenberg.org/files/70330/70330-h/70330-h.htm)
  describes adhesive plaster on the injured side of the chest and two padded wooden splints and a sling
  for the forearm. These are period examples with different emphases, not proof that one method was
  universal or used by a Tennessee doctor. The draft's unnamed doctor makes a clinical judgment,
  uses padded wood and a sling on the **left** and plaster strips on the **right**, returns to check
  the fingers, and expressly leaves possible chest complications unresolved; there is no radiography.
  The historical chest treatment is not modern medical instruction.
- **Fee and money — `INVENT`, context only.** A [1932 account of Robert Burns Pusey's Kentucky
  practice](https://content.time.com/time/subscriber/article/0,33009,743351-2,00.html), quoting his
  son's retrospective about the 1870s–80s, reports $10 to $25 for fractures or dislocations. That is
  a later recollection from a different town and state, not a Johnson City tariff or a verified charge
  for this combination of injuries or follow-up. The doctor's $10 charge is fictional. Joshua has
  90¢ in his pocket at the examination and borrows a $10 note Boone's brother entrusted to Boone for
  boards; he promises Boone repayment and later leaves 50¢ for Matthew's food. These are fictional
  story amounts, not verified feed, lodging, food, or medical prices; Joshua's $6 unpaid 1879
  mortgage interest and $400 principal remain separate. Boone's identification of Lish's mother as
  his sister is a fictional family detail consistent with Lish calling Boone his uncle in Chapter 6.
- **Handoff and scope.** Matthew is left alive with an invented employer and neighbor helping him;
  his later destination and any Treasury order are not assigned. At Harper's junction the search
  has not started in Joshua's sight. No conclusion about seizure authority, local filing, ledger
  custody, criminal sentencing, or the land claim is drawn from this scene.

## Chapters 14–17: fire, examination, shooting, and letters — provisional research

These are working plausibility checks, not author approval or proof of local practice. Chapters 14–17
await author review; Chapters 9–13 remain reviewed and primarily approved. The individual chapter
continuity and quality checks are in `docs/act-2-draft-review.md`.

- **Calendar — `INVENT` / checked arithmetic.** The fire is Monday, 17 November 1879; the fictional
  shooting is Thursday, 22 January 1880; the interest payment is Wednesday, 10 November 1880; and
  Jacob's letter is read Saturday, 11 December 1880. The locked story release date of 21 April 1881
  is four calendar months and ten days after the last date. Jacob expresses hope of release on that
  date; neither his letter nor the chapter establishes a historical rule that a sentence automatically
  ended then, or that he could be home that day.
- **Harper's barn — `LEAD` / `OPEN`.** In the 1878 Georgia case *United States v. Fears*, the court
  sustained a demurrer to an obstruction indictment because it did not allege facts establishing the
  deputy collector's authority. The court read R.S. §3177 as permitting entry for necessary examination
  in daytime or while premises were open at night, and §3453 as requiring specified circumstances of
  possession for a tax-fraud or tax-avoidance purpose before seizure [1](https://www.courtlistener.com/opinion/9305296/united-states-v-fears/).
  After that decision, the Act of March 1, 1879, ch. 125, §2, 20 Stat. 329 rewrote R.S. §3152 to
  extend specified powers of entry and examination, including those of §3177, to designated
  internal-revenue agents and apply the specified sections' enforcement provisions to them [2](https://www.govinfo.gov/content/pkg/STATUTE-20/pdf/STATUTE-20-Pg327-2.pdf).
  This is background, not proof of Parrish's appointment, the facts required for a particular entry or
  seizure, the paperwork he carries, authority to break or burn casks, or a claim against Harper's
  land. The search, papers, participants and call to the hired men are invented. The kegs' contents
  and proof, the ignition and spread through the barn, the rescue timing, and the fire's practical
  behavior need a separate material review. Section 3332's post-judgment apparatus provision is not
  authority for this burning.
- **Bakersville examination — `INVENT` / `OPEN`.** The room, clerk, questions, proposed amendment,
  selected extracts and certification are fictional mechanics. The omitted Folio 114 does not by
  itself prove a missing original, a requirement to include every entry, falsification, or a completed
  forfeiture. The 1878 trough and its removal before the March 1879 raid are established story facts;
  entry, custody, evidence, and extension to the mill tract remain subject to Gates 1 and 2 above.
- **Wound and aftermath — period example / `OPEN`.** S. D. Gross's 1861 *Manual of Military
  Surgery* discusses temporary compression for bleeding and care of the wounded [1](https://jdc.jefferson.edu/cgi/viewcontent.cgi?article=1006&context=milsurgusa).
  It does not establish this invented wound, the fatal interval, a veteran's actual training, local lay
  practice, or the handling of a deputy's body and papers in 1880. The scene is fiction, not current
  medical instruction. The deputy is unnamed and is not the historical Deputy Burns; the questioning
  and any subsequent official procedure remain unverified.
- **Money and letters — `INVENT` / `OPEN`.** The $6 plus $24 less $10 equals $20 in unpaid interest;
  the $400 principal and Boone's separate $10 loan are unchanged by that payment. The coins and notes,
  Hoss's receipt, the neighbor's work for boards, and all exchanges are fictional. Verify the actual
  instrument's terms, partial-payment treatment, possible remedies, and contemporary prices before
  asserting more. Margaret's earlier letter and Jacob's reply have no named prison, guard, postal
  route, censorship or smuggling method. Confinement, correspondence, release practice, and the
  subsequent official inquiry into the death remain open; the distinct Bureau inquiry into Parrish
  stays after the 1881 ambush under R-21.

## Chapters 18–28: Act Three — provisional research checkpoint

These scenes are inventions awaiting author review, not proof of nineteenth-century law, local
practice, or a historical case. The chapter-by-chapter quality and continuity checks, calculations,
and the complete story choices are in `docs/act-3-draft-review.md`.

- **Calendar and venue — `INVENT` / `LEAD` / `OPEN`.** The story selects Jacob's release on
  Thursday 21 April 1881, his arrival April 25, the ambush June 20, Margaret's statement August 4,
  Caleb's trial Monday October 17, the land hearing Tuesday October 18, and the mill bargain Thursday
  November 10. The weekdays have been independently checked. A [printed federal schedule](https://www.govinfo.gov/content/pkg/STATUTE-18/pdf/STATUTE-18-Pg119-2.pdf#page=5)
  places regular Statesville terms on the third Mondays of April and October; it does not establish
  the particular 1881 sitting, the fictional case or its procedures. The western district also had
  other venues. In Chapter 26, the government's “eight months” from the March 4 seizure to the
  November 17, 1879 fire is an approximate character statement: eight months and thirteen days.
  Intervening law, counsel, witness service, charges, sentence, fine, custody, release and prison
  administration remain open. Judge Dick is not given invented speech or personal acts.
- **Married woman's conveyance versus federal forfeiture — `LEAD` / `OPEN`.** [*Towles v. Fisher*,
  77 N.C. 437 (1877)](https://cite.case.law/nc/77/437/) concerns a married woman's land and an
  ineffective parol relinquishment, not federal revenue forfeiture. [*Scott v. Battle*, 85 N.C. 184](https://www.courtlistener.com/opinion/3903850/scott-v-battle/)
  concerns a defective conveyance and a purchaser's claim; it does not decide Margaret's federal
  case. CourtListener displays 5 October 1881, but that date appears on many cases in the volume and
  may be a database default. The [State Library](https://digital.ncdcr.gov/Documents/Detail/north-carolina-reports-1881-october-v.085/80568)
  identifies volume 85 with the October 1881 term and its original publication as 1882. Neither
  establishes the opinion's individual decision date or its communication to Statesville by October
  18. The draft therefore refers to the prior trial and appeal without saying the appellate decision
  was available. Check contemporary reports and resolve this provisional treatment with the author
  against R-20. The Boone fire is not evidence that no other copy of Margaret's old deed survives.
- **Federal reach and private sale — `OPEN`.** [*Dobbins' Distillery*](https://supreme.justia.com/cases/federal/us/96/395/)
  involved an owner leasing premises for distilling; it does not automatically resolve these facts.
  *Stowell* is an 1890 comparator and cannot be cited by an 1881 character. No source checked here
  establishes that the described cart road, water or adjacent mill brings the whole tract into a
  federal forfeiture. The draft leaves the claim pending and discloses it to the purchaser. Research
  any seizure, notice, joinder, title transfer, deed-of-trust release, recording, lien priority, and
  third-party right-of-way requirements; the fictional signed paper and price do not establish their
  legal effect. The old mortgage does not, by itself, prevent bonding a still on Margaret's separate
  land.
- **Wound, goods, and accounts — `INVENT` / `OPEN`.** [S. D. Gross's 1861 military-surgery manual](https://jdc.jefferson.edu/milsurgusa/)
  is background, not proof of the invented arm or horse injury, the treatment, or recovery. The
  powder-horn receipt, inquiry, affidavit, witnesses and their handling are fictional procedures.
  Lodging, feed, fees, payments and the $500 private price are story amounts, not verified tariffs or
  appraisals. No compounding, automatic foreclosure, final land judgment, or completed deed-of-trust
  release is inferred from the accounts.
- **Closing sound — `OPEN`.** The final blast is unlocated and not attributed to a particular crew,
  road, quarry or railway project. Tom's “come spring” report is a character's hearsay. Verify the
  geography, distance, local work and acoustics independently before treating any source or schedule
  as historical fact. No engine or railway whistle appears on the page.
