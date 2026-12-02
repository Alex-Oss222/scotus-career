# October Term 2008 close audit

October Term 2008 is not ready for the Close Commit. Ten findings remain. The 93 inventory rows account for 94 Court events and three additional Records admit sources. The two actions on row 74 are both accounted for. Paths below are relative to `terms/OT2008/` unless otherwise indicated.

## Unresolved findings

### F1 · Medium · The Davis annex treats Osborne as undecided

`records/in-re-davis_original-habeas-order_2009-08-17.md`, lines 108 and 154. Line 154 says *Osborne* has no current judgment. Line 108 leaves unclear why *Osborne* does not govern the petition. The June 18 decision affirms safeguarded access to evidence under §1983 to pursue Alaska’s postconviction remedy. It leaves the federal habeas consequences of established innocence open. See `records/district-attorneys-office-for-the-third-judicial-district-v-osborne_merits_2009-06-18.md`, lines 3, 71, 75, 81 and 149.

**Fix.** State the June 18 judgment at both references and distinguish its evidence-access holding from the original habeas petition in *Davis*. Explain the dissent’s reliance on *Herrera*, *House*, *Felker* and *Knowles* on that basis. The remaining later-dated Records contain no assertion that *Osborne* awaits decision.

### F2 · Medium · Holdings discloses an unpublished division in Davis

`close/HOLDINGS.candidate.md`, lines 14897 and 14911, gives full vote counts and identifies Justice Kennedy’s position on both directions. The *Davis* Record, line 171, limits publication to the noted writings. Its Public Projection names the eight participating Justices at line 189 and identifies the published positions at lines 197 and 203–207.

**Fix.** Attribute transfer and conditional protection to the per curiam order. Remove the two aggregate counts and the attribution of a position to Kennedy. State the public limit on the lineup, retain Sotomayor’s nonparticipation, and describe only the positions disclosed in the writings. Roberts supports transfer and opposes the conditional stay direction. Scalia and Thomas oppose both.

### F3 · Medium · The original-habeas rule blurs transfer power and the choice of district

`close/STANDARDS_AND_TESTS.candidate.md`, line 1657, and `records/in-re-davis_original-habeas-order_2009-08-17.md`, line 152, say §2241(d) permits the transfer to the district of conviction. The operative explanation in the *Davis* Record, lines 60, 100 and 213, assigns different functions to the two provisions.

**Fix.** At both locations identify 28 U.S.C. §2241(b) as the source of this Court’s power to transfer the petition for hearing and determination. State that §2241(d) makes the Southern District of Georgia a proper recipient because Davis was convicted there. In the reusable Standards entry, specify that, for custody under the judgment and sentence of a state court in a State with multiple federal districts, the districts of custody and conviction have concurrent jurisdiction.

### F4 · Medium · Standards gives the existing stay requirements a June 2009 effective date

`close/STANDARDS_AND_TESTS.candidate.md`, lines 4091, 4095 and 4097, attributes the full certiorari-stay standard to the June 9 *Chrysler* order and supplies only that date. *Coleman* and *Breard* already apply the requirements concerning a grant of review, prospects of reversal and irreparable harm to applications for stays of execution. See `close/HOLDINGS.candidate.md`, lines 14155–14161 and 15077. The *Chrysler* Record expressly continues those burdens and explains how a sale to a good-faith purchaser can impair relief. See `records/chrysler-sale-stay-applications_application_2009-06-09.md`, lines 204, 206 and 221.

**Fix.** Identify the earlier authority and dates for the existing stay requirements, including *Coleman* on May 20, 1992, and *Medellín* on August 5, 2008, for the role of competing equities. Confine the June 9 date to the application of those requirements to a bankruptcy sale under §363(m). Preserve the distinction between the eight Justices adopting the full explanation and the nine agreeing on the narrower ground for denial.

### F5 · Medium · Iqbal omits an eligible author from the balance pool

`records/ashcroft-v-iqbal_merits_2009-05-18.md`, line 152, excludes Stone-Zsela because he declines Part II. Lines 16 and 58 show that he joins Part I and the mandate, which contain every proposition stated for the Court. Part II speaks for four Justices. Under Engine §8 the ability to deliver that additional reasoning bears on author selection within the pool.

**Fix.** Include Stone-Zsela, whose count is five, in both the eligible list and the balance pool with Scalia, Kennedy, Thomas and Roberts. Distinguish eligibility to write the Court’s propositions from ability to deliver Part II when explaining the recorded assignment.

### F6 · Low · Montejo omits two Justices from its eligibility statement

`records/montejo-v-louisiana_merits_2009-05-26.md`, line 164, lists only Stone-Zsela, Souter and Breyer as eligible. Lines 63 and 160 establish that Stevens and Ginsburg also join the controlling rules and the operative mandate. Their disagreement concerns the three-Justice factual assessment in Part III.

**Fix.** Add Stevens and Ginsburg to the eligible-author list for the Court’s propositions and identify the extent of their Part III disagreement. Each has seven counted leads. With Stone-Zsela at five, he is the sole member of the balance pool.

### F7 · Low · The continuity chronology places the Ledbetter Act among May decisions

`workspace/continuity.md`, line 155, dates enactment to January 29 but places it between the May 18 entries for *Iqbal* and *Hulteen*. The same note’s current-law entry at line 277 gives the Act its proper place.

**Fix.** Move the enactment entry in “Completed Events and Admitted Sources” between *Van de Kamp* on January 26 (line 77) and *Carcieri* on February 24 (line 79). Keep January 29 as the enactment date and §6’s May 28, 2007 transition as a separate statutory rule.

### F8 · Low · The common tracker cutoff counts rows as Court events

`close/HOLDINGS.candidate.md`, line 4, `close/STANDARDS_AND_TESTS.candidate.md`, line 4, and `close/STANDING_STATE.candidate.md`, line 5, each state that the Court completed 93 events. Manifest line 82 assigns two Records to row 74. Ledger lines 78 and 82 identify the June 8 individual stay and the June 9 order on the applications.

**Fix.** Use the same cutoff in all three headers, “August 17, 2009, after 94 Court events on 93 inventory rows and three admitted sources.”

### F9 · Low · Four merits Records omit the field identifying a departure in disposition

Four audit annexes explain that the historical Court denied certiorari and that this Court decides the case on plenary review. Each omits the `**Historical departure:**` line used by the close index.

| Record and line | Question decided on plenary review |
|---|---|
| `records/crawford-v-roe_merits_2009-01-26.md`, line 83 | Missouri’s categorical restriction on transporting prisoners for abortion care |
| `records/holder-v-american-civil-liberties-union_merits_2009-04-29.md`, lines 136 and 151 | The permanent injunction against enforcement of the Child Online Protection Act |
| `records/federal-trade-commission-v-rambus-inc_merits_2009-06-22.md`, line 122 | Causation and competitive injury underlying the Commission’s orders |
| `records/navajo-nation-v-united-states-forest-service_merits_2009-06-29.md`, lines 131 and 158 | The religious-exercise claim concerning the use of reclaimed wastewater at the Peaks |

**Fix.** In each annex, give the existing comparison one `**Historical departure:**` line naming the change from denial of review to adjudication and the grounds on which the Justices resolve the live question. State that the historical denial discloses no individual merits vote. The *Arnold*, *Beretta*, *Utility Air* and *Hilliard* Records identify this same change of posture.

### F10 · Low · Five annexes omit the departure field for material differences in authority or relief

These Records explain a difference in the grounds published, the authority they carry or the relief specified. Each lacks the `**Historical departure:**` line that identifies the difference for the close index.

| Record and lines | Exact fix to the annex |
|---|---|
| `records/al-marri-v-spagone_transfer-and-disposition_2009-03-06.md`, lines 58, 113 and 134 | At line 134 label the comparison and identify the §10 explanation joined by all nine as the source of the express Rule 36, mootness and vacatur grounds on both dockets. The historical order states the disposition and cites *Munsingwear* without attributing individual reasons. |
| `records/summers-v-earth-island-institute_merits_2009-03-03.md`, lines 150 and 152 | Label the comparison at line 152. Identify the geographic-remedy question and the four dissenters’ reliance on *Lewis* and *eBay* for reconsideration of the nationwide injunction, conditional on their finding standing. The historical dissent leaves that remedy undecided. |
| `records/nken-v-holder_merits_2009-04-22.md`, lines 131 and 195 | At line 131 identify the express duration of interim protection as the remedial difference. The existing stay continues until the Fourth Circuit acts on remand. The historical merits disposition leaves the end date implicit. State the supporting remedial ground already recorded there. |
| `records/polar-tankers-inc-v-city-of-valdez_merits_2009-06-15.md`, lines 64–67, 124 and 140–145 | Label the comparison at line 143. The municipal property-tax comparison has five joins here and four historically. Stevens and Souter also resolve the two granted allocation questions in dissent on their stated Commerce Clause and due process grounds. The historical dissent does not decide them. Preserve the separate authority of the five-Justice proposition and the two dissenters’ grounds. |
| `records/cuomo-v-clearing-house-association_merits_2009-06-29.md`, lines 153 and 163 | At line 153 use the prescribed label for the existing explanation. Both historical writings rely on a reasoned *Watters* decision. Here the equal division supplies no controlling rationale, and each coalition rests on its independently identified grounds. |

## Reconciliation

The term checker passes with zero warnings. All eight brief splits are current. Each of the 94 judicial Public Projections matches its eleven-block entry in the generated Render Input and has a corresponding public render. The ledger matches the caption, event, result and lineage of all 97 Records. All 94 judicial Records carry `Original decision.` and all three Admitted Source Records carry `Original source admission.` The public entries agree on judgments, disclosed votes and joins, and remedies. Links and anchors in the Records, workspace and publication-form trackers resolve. The three tracker candidates are present for the Close Commit.

The §8 recount identifies 82 signed plenary lead opinions. Every stated numerical count and last-counted event agrees with the earlier eligible opinion tables across all eight chunks. The *Osborne* count includes 67 leads through *Polar Tankers*. The earlier assignments properly exclude its June 18 opinion under §8’s timing rule. F5 and F6 concern the eligibility statements.

| Admitted source | Manifest, ledger, continuity, neutral projection (line numbers in that order) | Effect at close |
|---|---|---|
| Lilly Ledbetter Fair Pay Act of 2009, Pub. L. 111-2, January 29 | 124 · 29 · 155 and 277 · 99 | Holdings preserves the former law outside §6 and identifies the compensation amendments at lines 32309, 76499 and 77361. Standards distinguishes the covered statutes, timing, backpay and pension treatment at lines 16968–16981. F7 concerns placement in the event list. |
| Justice Souter’s retirement, June 29 | 130 · 100 · 221 and 420 · 242 | Souter participates through the June 29 sitting. His retirement takes effect when the Court rises. |
| Justice Sotomayor’s accession, August 8 | 132 · 102 · 225 and 424 · 246 | Sotomayor fills the vacant seat as the junior Associate Justice. The OT2009 roster, seniority and all thirteen circuit allotments at Standing State lines 16–46 agree with the Composition register. |

The manifest, ledger, continuity note and neutral projection agree on the June 8 individual stay, the June 9 denial of all three stay applications and immediate lifting of the stay, the four June 18 judgments including *Osborne*, and the August 17 *Davis* order. Eight Justices decide *Davis*. Sotomayor takes no part. The district court receives the petition for hearing and determination. Its duty to protect an identified necessary step arises only if execution would defeat that step and lawful expedition cannot preserve it. Davis remains in state custody pending that determination.

Standing State lines 58–62 carry exactly five matters on this Court’s docket. The March 9 decision in *Kansas v. Colorado*, No. 105, Original, concludes the expert-fee exception and leaves the compensation accounting and conforming decree with the Special Master. *Nebraska v. Wyoming*, No. 108, Original, awaits allocation of litigation costs. *Kansas v. Nebraska*, No. 126, Original, awaits the Master’s certification concerning adoption of the groundwater model. The certiorari petitions in *Medellín v. Texas*, No. 08-5573, and *Center for Auto Safety v. Chrysler LLC*, No. 08-1513, remain pending. The transfer in *Davis* concludes the original proceeding in this Court.

Neither DIG (*Bell v. Kelly* or *Philip Morris USA Inc. v. Williams*) supplies a Holdings or Standards entry. The June 8 stay is Justice Ginsburg’s individual action and supplies none either. The *Brunner* entry concerns the showing for interim private enforcement. The June 9 *Chrysler* entries address the showing for a stay and reserve the underlying sale objections. The connected *al-Marri* and *Nken* proceedings support their respective threshold and merits rules. The *Davis* order supports transfer and the conditional direction governing this petition. F2–F4 identify the limits on how those authorities appear in the trackers.

## Accepted as recorded

Seven relative links in verbatim runtime excerpts point to prior-term Records. They occur in `runtime/OT_2008CHUNK1_PREFLIGHT_ADDENDUM.md` at lines 309, 315, 493, 845 and 859, `runtime/OT_2008CHUNK2_PREFLIGHT_ADDENDUM.md` at line 467, and `runtime/OT_2008CHUNK5_PREFLIGHT_ADDENDUM.md` at line 239. Each cited Record exists in its own term. Resolving the paths as written would require adding copies of those Records under OT2008.

READY FOR CLOSE COMMIT: NO
