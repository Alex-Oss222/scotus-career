# October Term 2010 close audit

October Term 2010 has one unresolved discrepancy and is not ready for the Close Commit. The continuity note misstates how two manifest event types compare with the case inventory. The legal-substance review finds no discrepancy in the judgments, controlling law, or closing docket.

## Unresolved finding

**F-01 · Low · Event-type comparison in `workspace/continuity.md:9`.** The last sentence says the manifest and case index agree on event type in every row. For *Costco*, the inventory describes an equally divided affirmance at `case-list.md:23`. The manifest identifies a plenary merits decision at `workspace/manifest.md:18`, and the Court reversed and remanded 5–3. For *Tolentino*, the inventory describes dismissal of the writ at `case-list.md:65`. The manifest identifies a plenary merits decision at `workspace/manifest.md:50`, and the Court vacated and remanded 7–2. The continuity note gives both judgments accurately at lines 45 and 77.

**Exact fix.** In the last sentence of `workspace/continuity.md:9`, remove “event type” from the list of fields that agree in every row. Add this sentence immediately afterward. “The event types also agree except in rows 4 and 36, where the manifest identifies the plenary merits decisions in *Costco* and *Tolentino*.”

## Verified close state

**Coverage and chronology.** The term checker passes with zero warnings. The 95 scheduled proceedings and one admitted source account for all 96 Records. Each bounded Public Projection matches its block in the seven Render Inputs. The seven renders preserve the events, component judgments, disclosed votes, opinion joins, remedies and participation. The ledger reproduces each Record’s opening fields in effective-date and case-name order. All 95 judicial Records carry “Original decision.” in the fourth field, and the source carries “Original source admission.” All seven runtime splits are current. The active relative links and publication-destination anchors resolve. The three closing candidates share the July 7, 2011 cutoff, and the close directory contains no superseded candidates or temporary pass notes.

**Oneida ordinance.** The sole Admitted Source Record establishes Ordinance No. O-10-1 as effective November 29, 2010. The dated entries appear at `workspace/manifest.md:115`, `workspace/ledger.md:9`, `workspace/continuity.md:43` and `workspace/neutral-projection.md:143`. The Holdings and Standards candidates carry the Nation’s irrevocable, perpetual waiver of immunity from state, county and local real-property-tax foreclosure throughout the United States. They preserve the Nation’s other defenses to tax liability and amount. The January 10 *Madison County* remand leaves the ordinance’s effect on the foreclosure proceedings to the Second Circuit. See `close/HOLDINGS.candidate.md:34021` and `close/STANDARDS_AND_TESTS.candidate.md:21796`.

**Pending docket and Court composition.** The four workspace files agree on the proceedings and their outcomes. The latest applicable Records support the eleven matters in `close/STANDING_STATE.candidate.md` at lines 58–68.

- Eight matters carry without an OT2010 event. They are *Kansas v. Colorado*, No. 105, Original, *Nebraska v. Wyoming*, No. 108, Original, *Kansas v. Nebraska*, No. 126, Original, *South Carolina v. North Carolina*, No. 138, Original, *Alabama v. North Carolina*, No. 132, Original, the *Medellín* and *Center for Auto Safety* petitions, Nos. 08-5573 and 08-1513, and *Noriega v. Pastrana*, No. 09-35.
- The May 2 decision in *Montana v. Wyoming*, No. 137, Original, disposes of the irrigation-efficiency exception. The new-acreage, storage and groundwater claims and the recommitted curtailment exception remain before the Special Master. The July 7 order leaves the *Leal Garcia* certiorari petitions pending in Nos. 11-5001 and 11-5081. It disposes of all three stay applications and the original habeas petition, No. 11-5002.
- The June 27 decision closes *United States v. Juvenile Male*. The closing docket contains only the eleven pending matters above. At the OT2011 opening, the nine Justices, their seniority and all thirteen circuit allotments match the OT2010 opening under the Composition register. The standing referral practice carries forward.

**Controlling authority.** Neither *Schindler Elevator* nor *Flores-Villar* supplies a holding or standard. Both judgments stand by equal division. The reasoned summary dispositions in *Wilson*, *Swarthout*, *Felkner*, *Bobby* and *Juvenile Male* enter the candidates only on the grounds the Court decided. *Montana* supplies the Yellowstone Compact rule for improved irrigation within the existing appropriation. The *Leal Garcia* entries preserve the five-Justice ground on 11A1 and the unanimous grounds on 11A21, 11A2 and the original writ. The candidates preserve the limits on fractured decisions, including the five-Justice evidentiary holding and four-Justice targeting rationale in *Nicastro*, and the absence of a common exclusion rationale in *Sykes*. No entry gives controlling force to an individual view, a plurality rationale, an assumption, a reserved question or a matter outside the grant.

| Decision | Scope verified in the closing candidates |
|---|---|
| *Skinner* | A sufficient showing requires effective access. The district court determines whether the showing is met and sets protective terms. |
| *Whiting* | Arizona must obtain the federal worker-status determination. The state tribunal considers only that determination on status and decides employer culpability and the licensing consequence. |
| *Kasten* | Fair notice can make an oral or written complaint sufficient as to form. Coverage of a complaint made solely to the employer remains open. |
| *Bruesewitz* | The design-claim bar reaches both negligent design and strict liability. Faulty preparation, directions and warnings retain their distinct statutory treatment. |
| *DePierre* | The former penalties require proof beyond a reasonable doubt of chemically basic cocaine and the applicable whole-mixture weight. The Guidelines definition governs its own calculation. |
| *Astra* | A covered facility cannot enforce the standard §340B agreement as a third-party beneficiary where the agreement repeats the statutory ceiling and supplies no independent pricing promise. |
| *Montana* | Article V(A) protects the January 1, 1950 appropriation. Reduced return flow from more efficient irrigation alone does not establish breach on the facts the Court decided. |

**Opinion assignments and departures.** All seven chunks’ assignment counts, eligible pools and authors agree with the opinion tables available at assignment under Engine §8. The 86 counted opinions divide nine each for Stone-Zsela, Scalia, Sotomayor and Kagan, and ten each for Kennedy, Thomas, Ginsburg, Breyer and Roberts. The April 4 *Pinholster* count and the June 20 counts follow the event-date and same-day ordering rules. None of the 56 later-dated Records treats *Pinholster* as undecided in its own account. The departure entries in *Hogan*, *Mills*, *Apex Oil*, *Keating*, *Tiffany* and *Mohamed* identify the difference between denial of review and a decision on the merits. *Goodyear* identifies the continuing force of *Metropolitan Life*. *Nicastro* identifies Breyer’s limited join in Part I. Each account agrees with the stated grounds and opinion joins.

## Accepted as recorded

Nine earlier-term Record links appear in both `runtime/OT_2010CHUNK1_PREFLIGHT_C.md`, beginning at line 134, and `runtime/OT_2010CHUNK1_PREFLIGHT_ADDENDUM.md`, beginning at line 1722. Each target exists in its own term. Resolving those relative paths as written would require adding duplicate Record files under OT2010.

READY FOR CLOSE COMMIT: NO
