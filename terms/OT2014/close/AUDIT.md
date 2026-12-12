# October Term 2014 close audit

October Term 2014 is **not ready for the Close Commit**. All 117 scheduled Court events are complete, and none is stopped. Four Low findings remain. They concern the number of January 20 events in *Teva*, the description of the inventory columns, and two judicial Records that comment on preliminary material. The legal-substance audit finds no discrepancy in a judgment, vote, opinion join, holding, remedy, assignment or matter carried forward. Paths below are relative to `terms/OT2014/` unless otherwise indicated.

## Unresolved findings

### F01 · Low · Teva understates the January 20 calendar

The last sentence at `records/Teva_Pharmaceuticals_USA_Inc_v_Sandoz_Inc_merits_2015-01-20.md:12` says “Both January 20 matters.” The ledger lists *Christeson*, *Holt* and *Teva* on that date. The manifest identifies the same three in its shared-date table. Each uses the law in force before that day. See `workspace/ledger.md:21–23` and `workspace/manifest.md:153`.

**Exact fix.** Replace the last sentence of line 12 with “Christeson, Holt and Teva each use the law in force before January 20, 2015.”

### F02 · Low · The workspace misidentifies the inventory columns and calendar categories

At `workspace/manifest.md:11`, the sixth column is headed `Date basis`. Its 117 cells contain the inventory’s event types, including “Merits decision” and “Per curiam summary disposition.” Line 5 describes named date-origin markers that appear in neither table. The corresponding paragraphs at `workspace/continuity.md:2464` and `workspace/neutral-projection.md:2340` use those markers to identify the 43 grants and say MERITS applies throughout. The inventory marks the grants with **+**. It classifies 116 events as MERITS and *Kansas v. Nebraska and Colorado*, No. 126, as ORIGINAL. The dates, grant identities and completed proceedings agree. See `case-list.md:3–9,36,148` and `workspace/manifest.md:37`.

**Exact fix.** Rename the sixth manifest column `Event type`. Replace the last sentence of manifest line 5 with “The Event date column gives the operative date for each scheduled proceeding.” In both narrative paragraphs, give the 116 MERITS and one ORIGINAL categories, identify the 43 grants by the inventory’s **+** and the manifest’s `Granted for merits review.` opening stage, and state that the listed dates govern. Retain the June 26 entering-law dependency between *Obergefell* and *Din*.

### F03 · Low · The Shelby Record contains a docket-verification note

The final sentence at `records/Johnson_v_City_of_Shelby_merits_2014-11-10.md:32` compares a preliminary header with the reported decision. The Record gives No. 13-1318 at lines 1, 8 and 40. The comparison adds nothing to the Justices’ positions or the source for the docket number.

**Exact fix.** Delete only the last sentence of line 32. Retain the Justice-specific grounds and the citation to 574 U.S. 10 at line 40.

### F04 · Low · The Sheehan Record comments on the preliminary participation entry

At `records/City_and_County_of_San_Francisco_v_Sheehan_merits_2015-05-18.md:52`, the second sentence discusses the neutral packet’s initial silence. The first sentence states the participation fact. The Record independently identifies Breyer’s nonparticipation at argument and decision at lines 8 and 70.

**Exact fix.** Delete only the second sentence of line 52. Retain the first sentence and the account of each participating Justice’s position.

## Accepted as recorded

The *Johnson v. City of Shelby* brief gives No. 13-483 at `briefs/OT_2014CHUNK1.md:102`. The inventory, manifest, judicial Record, ledger and public decision identify No. 13-1318. Only an edit to the supplied brief would resolve its docket field. This input discrepancy does not affect readiness.

## Events, chronology and assignments

The manifest, ledger, continuity event table and neutral projection account for the same 117 judicial Records through June 29, 2015. There is no admitted noncase source. The ledger reproduces each Record’s caption, event, date, result and exact fourth-field value, `Original decision.` The 43 inventory entries marked **+** match the 43 opening grants in Standing State and the manifest. Every grant has a concluded disposition and carries nothing forward. Every other scheduled matter has a completed event. The unscheduled proceedings agree in the manifest, continuity note and neutral projection and have no term event in the ledger.

The May 18 *Sheehan* entry is completed at `workspace/manifest.md:79` and `workspace/ledger.md:70` (row 64). The judicial Record, chunk 5 Render Input and public decision give the partial disposition. The continuity note and neutral projection identify the officers’ outstanding question. There is no stopped-matter entry. *Holt* uses the common January 20 baseline, and *Kwai Fun Wong and June* identifies what *Christeson* decided about independent counsel. *Silva-Trevino* treats *Sheehan* as a procedural dismissal. *Taylor* derives its review principles from the decisions that establish them. No Record treats *Christeson*, *Obergefell* or *Din* as awaiting decision, or the May 18 order as unissued. F01 concerns the size of the January 20 group.

All eight chunks’ assignment statements reconcile to the opinion tables under Engine §8. The 106 counted signed leads are Stone-Zsela 11, Scalia 11, Kennedy 13, Thomas 11, Ginsburg 12, Breyer 12, Roberts 12, Sotomayor 12 and Kagan 12. *Christeson* is the fifteenth Court event. Its Record at line 26 identifies ten earlier **counted leads**, the last by Ginsburg in *Nathan*. Its unsigned decision adds none to *Holt* or *Teva*. *Klayman* counts through *Yates* and sorts before *Ross*. Kagan’s *Klayman* lead was unavailable when Scalia received *Ross*. Both leads enter the March 3 count in *Direct Marketing*.

The full-caption order on June 26 is *John F. Kerry v. Fauzia Din*, *Johnson v. United States*, then *Obergefell v. Hodges*, as the ledger shows at lines 116–118. The dependency at manifest lines 123 and 158 makes *Obergefell* effective for the law entering *Din*. The assignment statements apply the separate §8 rule.

| Record | Count and assignment |
|---|---|
| *Din*, line 109 | 109 earlier judicial events yield 98 counted leads. Eleven earlier actions carry none. Kennedy’s June 25 opinion in *Inclusive Communities* is last. Breyer receives the assignment. |
| *Johnson*, line 59 | At assignment, 98 leads are available and Breyer has 11. In full-caption order his *Din* opinion supplies lead 99 and raises his total to 12. The Record gives both pools. Stone-Zsela qualifies in each and writes. |
| *Obergefell*, lines 26–28 | 100 leads precede the assignment through Stone-Zsela’s *Johnson* opinion. Breyer has 12. The pool comprises Sotomayor at 10 and Stone-Zsela and Kagan at 11. Sotomayor writes. |
| *Parkcentral*, June 27, line 61 | All three June 26 leads are included. Breyer has 12 and Sotomayor 11. Sotomayor’s *Obergefell* is the last counted opinion. |

The sources and audit annexes in *Christeson*, *Obergefell* and *Din* identify the authorities, evidentiary limits and Justice-specific comparisons. They contain no working-file paths, self-referential filenames or validation reports.

## Controlling law and public decisions

The opinion tables, Public Projections, renders and candidate trackers agree on participation, judgment by component, joins, remedies and the force of each rationale. No Record affirms by an equally divided Court. Individual commitments and historical departures support the coalitions recorded. For example, *Wellness* has six votes on informed consent and five on the remand instruction. In *Zivotofsky* the passport judgment has six votes and the consular-report judgment five. In *Joseph*, seven reject categorical foreclosure of the sentencing argument and five require supplemental briefing.

The calendar description does not determine precedential force. The reasoned summary decisions in *Lopez v. Smith*, *Johnson v. City of Shelby*, *Carroll v. Carman*, *Glebe v. Frost*, *Christeson v. Roper*, *Grady v. North Carolina*, *Woods v. Donald* and *Taylor v. Barkes* supply only what each necessarily decides. None supplies a counted lead. *Christeson* reverses and remands for independent counsel, 8–1. Thomas would hear the case on full briefing and argument. Seven support prompt appointment on return. The Chief would make appointment effective at once. *Risen* is a unanimous per curiam with no counted lead. It vacates only the testimonial portion of the Fourth Circuit judgment and sends the subpoena dispute back for dismissal as moot.

| Decision | Authority carried into Holdings and Standards |
|---|---|
| *Holder v. Silva-Trevino* | The June 1 unsigned order dismisses the writ as improvidently granted. It announces no public vote, opinion or separate writing. Neither tracker derives a holding from it. |
| *Sheehan* | Ginsburg explains the 7–1 dismissal of the City’s Title II question. Stone-Zsela dissents. Breyer takes no part, as in *Commil*. The explanation adds no counted lead. Holdings lines 16368–16383 confine it to the changed presentation and effect of dismissal. Standards derives no test from it. |
| *Woods* | The unsigned 5–4 decision on written submissions rejects presumed prejudice on the critical-stage ground. No further remand instruction has a majority. |
| *Guerrero* | The common remand on counts 1–3 controls. Neither additional proposed remedial instruction has five votes. |
| *Din* | Five support the intelligible-reason requirement and limited remand. Four join Part II-B. The no-deprivation ground has three votes and the assumed-interest ground two. Neither supplies a rule of the Court. |
| *Obergefell* | Seven join equal protection on licensing and recognition. Six join each liberty holding. Roberts withholds both liberty joins. The Chief alone gives the additional sex-classification ground. |
| *Michigan v. EPA* | The threshold finding requires consideration of material costs. The existing standards continue on remand. Only the Chief would require an enforceable timetable and retained appellate supervision. |
| *Kansas v. Nebraska and Colorado*, No. 126 | The original-action decree controls. The $3.7 million compensation award is unanimous, the $1.8 million recovery of gains carries 7–2, and the accounting method carries 6–3. |

The Holdings candidate’s 169 term-dated sections correspond to 116 judicial Records. *Silva-Trevino* supplies none. The candidates preserve the limits on assumptions, reserved questions, questions outside the grant and remedies supported only by individual Justices.

## Docket at the OT2015 opening

The closing Standing State must carry the following matters, plus any other the Records leave open on the Court’s own docket. Each listed stage agrees with its latest judicial action. Line numbers in the first column refer to `close/STANDING_STATE.candidate.md`.

| Line | Matter | Stage established by the latest Record |
|---:|---|---|
| 58 | *Kansas v. Colorado*, No. 105, Original | The March 9, 2009 costs decision preserves the Special Master’s compensation accounting and conforming decree. |
| 59 | *Nebraska v. Wyoming*, No. 108, Original | The November 13, 2001 decree reserves the outstanding litigation costs for further order. |
| 60 | *Medellín v. Texas*, No. 08-5573 | The August 5, 2008 action leaves the certiorari petition on the ordinary docket. |
| 61 | *Center for Auto Safety v. Chrysler LLC*, No. 08-1513 | The petition remains pending after the June 9, 2009 action on the sale-stay applications. |
| 62 | *South Carolina v. North Carolina*, No. 138, Original | The January 20, 2010 intervention decision leaves allocation and decree terms with the Master. Duke Energy and the Catawba River Water Supply Project intervene. Charlotte is excluded. |
| 63 | *Alabama v. North Carolina*, No. 132, Original | Under the June 1, 2010 decision, Counts III–V return to the Master for submissions, evidence if needed and a report to the Court. |
| 64 | *Noriega v. Pastrana*, No. 09-35 | The June 29, 2010 order defers judgment for a current return on custody and relief, an opportunity to respond and any necessary findings. |
| 65 | *Montana v. Wyoming*, No. 137, Original | The May 2, 2011 decision leaves acreage, storage and groundwater issues and the recommitted curtailment issue with the Master. |
| 66 | *Leal Garcia v. Texas*, No. 11-5001 | The July 7, 2011 action leaves this certiorari petition pending. |
| 67 | *Leal Garcia v. Thaler*, No. 11-5081 | The same action leaves this separate certiorari petition pending. |
| 68 | *Unite Here Local 355 v. Mulhall*, No. 12-99 | The writ argued November 13, 2013 remains pending under the December 10, 2013 supplemental-briefing order. |
| 69 | *City and County of San Francisco v. Sheehan*, No. 13-1412 | Argued March 23, 2015. The May 18 dismissal leaves the Ninth Circuit’s return of the City’s Title II claim in place. Sergeant Reynolds’s and Officer Holder’s qualified-immunity question remains before this Court. |

*Sheehan* is the sole addition to the opening docket and falls outside the 43 lower-court grants. No proposed disposition or further order on the officers’ question has five votes of the eight participants. The Court sets no reargument or return date. The Public Projection and workspace describe the pending question without disclosing the division among the Justices.

*Kansas v. Nebraska and Colorado*, No. 126, Original, has a completed February 24 event. The Record disposes of the exceptions, enters the decree and leaves the Compact Administration its ordinary functions. The Court retains jurisdiction to enforce the decree. No enforcement application awaits decision, and the decree requires no further filing or report to this Court. Its omission from the closing docket agrees with the Record. See `records/Kansas_v_Nebraska_and_Colorado_original_2015-02-24.md:71,77–81,124`, `workspace/continuity.md:2466` and `workspace/neutral-projection.md:2342`.

The other mandates, transfers and provisions for continuing relief require action below or concern concluded matters. The closing docket carries no decided case. The opening roster and seniority match the OT2015 Composition register, and all thirteen circuit allotments and the standing referral practice continue from OT2014.

## Deterministic checks and tracker cutoff

The term checker passes. All eight runtime splits match the briefs. Each of the 117 Records supplies its eleven public blocks verbatim to the proper Render Input, and the eight public renders contain one entry per event. Local docket references resolve. The judicial Records contain no links to working copies in freeze/, runtime/ or entering-law/. All 4,716 internal candidate links and their anchors resolve at the intended publication locations. The checker’s five warnings identify statutory citations within valid heading fragments. The opening Holdings volumes match the continuous register. The three staged tracker candidates are present.

The candidates agree on completed term, edition and cutoff. The processed-through value at `close/HOLDINGS.candidate.md:4`, `close/STANDARDS_AND_TESTS.candidate.md:4` and `close/STANDING_STATE.candidate.md:5` is **June 29, 2015, after all 117 completed OT2014 Court events.** It ends there.

READY FOR CLOSE COMMIT: NO
