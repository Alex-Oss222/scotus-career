# October Term 2014 term-close audit

October Term 2014 is **not ready for the Close Commit**. All 117 scheduled Court events have judicial Records, and none is stopped. The outstanding findings concern the status of *Sheehan*, the authority attributed to it in *Taylor*, the June 26 assignment sequence and material in the Records that describes their preparation. File references below are relative to `terms/OT2014/` unless another term or the repository root is identified.

## Unresolved findings

### F01 · Medium · The manifest classifies a completed partial disposition as stopped

`workspace/manifest.md:79` links the May 18 *Sheehan* Record in the component column but marks the event stopped. The ledger records the completed event at `workspace/ledger.md:70` (row 64). The Record at `records/City_and_County_of_San_Francisco_v_Sheehan_merits_2015-05-18.md:2–3,70–82,106` dismisses the City's Title II question, 7–1, and leaves the officers' question pending. The label also appears under stopped matters in `render-inputs/OT_2014CHUNK5.md:5–6` and as a public workflow blocker in `output/OT_2014CHUNK5.md:1012–1016`. The public case entry itself gives the correct disposition at lines 210–227.

**Fix.** Set the manifest Status cell to `Completed: City_and_County_of_San_Francisco_v_Sheehan_merits_2015-05-18.md`. Clear the duplicate component-Record cell. Regenerate the chunk 5 Render Input without a stopped-matter item, and remove the trailing Workflow Blockers section from the chunk 5 output. Keep the pending question in the case entry and carry-forward docket. The continuity note at lines 7, 76, 788 and 2486 and the neutral projection at lines 7 and 666 already distinguish the two questions.

### F02 · Medium · Taylor attributes review principles to an undecided question

`records/Taylor_v_Barkes_merits_2015-06-01.md:14` lists *Sheehan* among the cases supplying review principles for the administrators' qualified-immunity appeals. *Sheehan* supplies grounds for dismissing the City's statutory question. Its Record at lines 20, 28, 34, 56 and 106 leaves the officers' immunity question awaiting decision.

**Fix.** Remove *Sheehan* from the sentence listing qualified-immunity review authorities and delete the following instruction to consult the Taylor revalidation. Retain the distinction between later review authorities and the law giving officers notice as of November 2004. *Taylor*'s own holding, that both administrators receive judgment on these federal damages claims, does not depend on *Sheehan*.

### F03 · Low · Din gives the wrong number of earlier Court events

`records/Kerry_v_Din_merits_2015-06-26.md:109` reports 110 earlier Records. The full caption places *John F. Kerry … v. Fauzia Din* at row 110, after 109 judicial Records (`workspace/ledger.md:115–118`). Eleven of those 109 supply no counted lead. **Fix.** Give 109 earlier Court events and 98 counted leads at line 109. *Din* is the only Record that gives a total number of earlier Records. *Christeson* correctly gives ten earlier **counted leads** at lines 26 and 101. *Obergefell* gives individual lead counts at line 26.

### F04 · Medium · The June 26 assignment statements use inconsistent same-day counts

The ledger follows full-caption order on lines 116–118. The manifest at lines 7, 123 and 158 makes the marriage holdings in *Obergefell* effective for *Din*. That dependency governs entering law. Engine §8 (`foundation/ENGINE.md:283–287`) separately orders assignments by event date and then case name, taking authors from opinion tables available at the assignment. The Records identify Kennedy in *Inclusive Communities* (line 83), Breyer in *Din* (lines 31 and 35–37), Stone-Zsela in *Johnson* (line 85) and Sotomayor in *Obergefell* (lines 122 and 126–127).

| Record and affected lines | Discrepancy and exact reconciliation |
|---|---|
| `records/Kerry_v_Din_merits_2015-06-26.md:109` | The count includes the Chief's *Johnson* lead even though that caption sorts after *John F. Kerry*. End the count at Kennedy's June 25 *Inclusive Communities* opinion. Set Stone-Zsela to 10. The resulting total is 98 and the named pool is unchanged. *Obergefell* supplies entering law but follows *Din* in this count. |
| `records/Johnson_v_United_States_merits_2015-06-26.md:61` | The statement starts June 26 with the June 25 counts, with Breyer at 11 and in the pool. Those figures describe the opinions available when *Johnson* was assigned first. The sequence within the same Run conflicts with §8. Reconcile the statement to its actual assignment point and the required order. In full-caption order *Din* precedes *Johnson*, the last lead is Breyer's, 99 leads precede this case, Breyer has 12, and the pool comprises Stone-Zsela, Scalia, Roberts, Sotomayor and Kagan. A later-written Record does not retroactively enter an assignment. |
| `records/Obergefell_v_Hodges_merits_2015-06-26.md:26,28` | The statement counts through *Johnson* but omits Breyer's signed *Din* lead and includes him in the pool. Count 100 leads through *Johnson*. Set Breyer to 12. The eligible pool comprises Sotomayor at 10 and Stone-Zsela and Kagan at 11. Distinguish Breyer's substantive fit at line 28 from membership in that pool. |

**Fix.** Reconcile the counts, last counted opinions and pools at those lines to the signed opinion tables and the two ordering rules above. The authors named in the three opinion tables fall within the corresponding full-caption pools. The discrepancy identifies no different author, join or judgment for adoption. *Parkcentral* at `records/Parkcentral_Global_Hub_Ltd_v_Porsche_Automobile_Holdings_SE_merits_2015-06-27.md:63` includes all three June 26 leads, with Breyer at 12 and Sotomayor at 11.

### F05 · Low · Judicial Records cite working files in place of legal sources or as evidence of verification

The following 80 Records contain 311 relative links into the term's working material. There are 241 links into `freeze/`, 65 into `entering-law/` and five into `runtime/`. The target files exist. The defect is the working-file citation in the judicial Record. The affected Record counts for chunks 1 through 8 are 14, 15, 15, 0, 10, 15, 0 and 11.

**Fix at every listed line.** Remove the relative links and the clauses that do no more than point to the handoff or claim validation. Where a clause relies on a source for entering law, identify the statute, judicial decision, docket submission or earlier effective Record that the reading copy reproduces. Keep legally material limits on the evidence, the date cutoff, and each Justice's substantive commitment and comparison. Where a line consists solely of working-file pointers, remove that line.

| File under `records/` | Lines |
|---|---|
| `Alabama_Department_of_Revenue_v_CSX_Transportation_Inc_merits_2015-03-04.md` | 10, 82 |
| `Alabama_Legislative_Black_Caucus_v_Alabama_merits_2015-03-25.md` | 10, 111 |
| `Arizona_State_Legislature_v_Arizona_Independent_Redistricting_Commission_merits_2015-06-29.md` | 10, 59, 84 |
| `Baker_Botts_L_L_P_v_ASARCO_LLC_merits_2015-06-15.md` | 78 |
| `BandB_Hardware_Inc_v_Hargis_Industries_Inc_merits_2015-03-24.md` | 10, 81 |
| `Bank_of_America_N_A_v_Caulkett_merits_2015-06-01.md` | 90 |
| `Black_v_United_States_merits_2015-06-04.md` | 103 |
| `Brumfield_v_Cain_merits_2015-06-18.md` | 91 |
| `Brumfield_v_City_of_Chicago_merits_2015-02-24.md` | 14, 36, 56 |
| `Carroll_v_Carman_merits_2014-11-10.md` | 12, 42 |
| `CashCall_Inc_v_Inetianbor_merits_2015-06-25.md` | 10, 36, 57 |
| `Commil_USA_LLC_v_Cisco_Systems_Inc_merits_2015-05-26.md` | 85 |
| `Comptroller_of_the_Treasury_of_Maryland_v_Wynne_merits_2015-05-18.md` | 81 |
| `County_of_Maricopa_v_Lopez_Valenzuela_merits_2015-06-16.md` | 83 |
| `Dart_Cherokee_Basin_Operating_Co_LLC_v_Owens_merits_2014-12-15.md` | 12, 43 |
| `Department_of_Homeland_Security_v_MacLean_merits_2015-01-21.md` | 14, 36, 54 |
| `Department_of_Transportation_v_Association_of_American_Railroads_merits_2015-03-09.md` | 10, 80 |
| `Direct_Marketing_Association_v_Brohl_merits_2015-03-03.md` | 10, 82 |
| `Elonis_v_United_States_merits_2015-06-01.md` | 120 |
| `Equal_Employment_Opportunity_Commission_v_Abercrombie_Fitch_Stores_Inc_merits_2015-06-01.md` | 104 |
| `Esquenazi_v_United_States_merits_2015-05-22.md` | 79 |
| `Federal_Communications_Commission_v_Verizon_merits_2015-03-16.md` | 10, 90 |
| `Gelboim_v_Bank_of_America_Corp_merits_2015-01-21.md` | 14, 34, 50 |
| `GenOn_Power_Midwest_L_P_v_Bell_merits_2015-03-24.md` | 10, 72 |
| `Glebe_v_Frost_merits_2014-11-17.md` | 12, 44 |
| `Glossip_v_Gross_merits_2015-06-29.md` | 10, 40, 71 |
| `Hana_Financial_Inc_v_Hana_Bank_merits_2015-01-21.md` | 14, 34, 52 |
| `Harris_v_Viegelahn_merits_2015-05-18.md` | 68 |
| `Heien_v_North_Carolina_merits_2014-12-15.md` | 12, 46 |
| `Henderson_v_United_States_merits_2015-05-18.md` | 70 |
| `Holder_v_Silva_Trevino_merits_2015-06-01.md` | 80 |
| `Holt_v_Hobbs_merits_2015-01-20.md` | 14, 36, 58 |
| `Integrity_Staffing_Solutions_Inc_v_Busk_merits_2014-12-09.md` | 12, 41 |
| `James_v_United_States_Medina_v_Arizona_merits_2015-03-06.md` | 10, 91 |
| `Jennings_v_Stephens_merits_2015-01-14.md` | 12, 43 |
| `Jesinoski_v_Countrywide_Home_Loans_Inc_merits_2015-01-13.md` | 12, 40 |
| `Johnson_v_City_of_Shelby_merits_2014-11-10.md` | 12, 40 |
| `Johnson_v_United_States_merits_2015-06-26.md` | 10, 36, 63 |
| `Jones_v_United_States_merits_2015-03-03.md` | 10, 78 |
| `Kansas_v_Nebraska_and_Colorado_original_2015-02-24.md` | 14, 37, 61 |
| `Katzin_v_United_States_merits_2015-03-16.md` | 10, 100 |
| `Kellogg_Brown_and_Root_Services_Inc_v_United_States_ex_rel_Carter_merits_2015-05-26.md` | 81 |
| `Kindred_Nursing_Centers_East_LLC_v_National_Labor_Relations_Board_merits_2015-02-09.md` | 14, 34, 52 |
| `King_v_Burwell_merits_2015-06-25.md` | 10, 48, 75 |
| `Klayman_v_Obama_merits_2015-02-27.md` | 10, 76 |
| `Lopez_v_Smith_merits_2014-10-06.md` | 12, 41 |
| `Lotes_Co_v_Hon_Hai_Precision_Industry_Co_merits_2015-05-29.md` | 77 |
| `MandG_Polymers_USA_LLC_v_Tackett_merits_2015-01-26.md` | 14, 36, 56 |
| `Mellouli_v_Lynch_merits_2015-06-01.md` | 91 |
| `Michigan_v_Environmental_Protection_Agency_merits_2015-06-29.md` | 12, 52, 79 |
| `Mingo_Logan_Coal_Co_v_Environmental_Protection_Agency_merits_2014-12-12.md` | 12, 40 |
| `MiniFrame_Ltd_v_Microsoft_Corp_merits_2015-02-09.md` | 14, 36, 56 |
| `National_Association_of_Convenience_Stores_v_Board_of_Governors_of_the_Federal_Reserve_System_merits_2015-06-25.md` | 10, 54, 77 |
| `Nomura_Home_Equity_Loan_Inc_v_National_Credit_Union_Administration_Board_merits_2015-05-29.md` | 87 |
| `North_Carolina_State_Board_of_Dental_Examiners_v_Federal_Trade_Commission_merits_2015-02-25.md` | 14, 35, 57 |
| `Novell_Inc_v_Microsoft_Corp_merits_2015-01-23.md` | 14, 35, 53 |
| `Obergefell_v_Hodges_merits_2015-06-26.md` | 10, 66, 87 |
| `Omnicare_Inc_v_Laborers_District_Council_Construction_Industry_Pension_Fund_merits_2015-03-24.md` | 10, 89 |
| `Parkcentral_Global_Hub_Ltd_v_Porsche_Automobile_Holdings_SE_merits_2015-06-27.md` | 10, 38, 65 |
| `Perez_v_Mortgage_Bankers_Association_merits_2015-03-09.md` | 10, 89 |
| `Pierre_v_Holder_merits_2015-02-24.md` | 14, 36, 58 |
| `Reyes_Mata_v_Lynch_merits_2015-06-15.md` | 81 |
| `Rocky_Mountain_Farmers_Union_v_Corey_merits_2015-05-18.md` | 93 |
| `Rodriguez-Castellon_v_Holder_merits_2015-03-16.md` | 10, 82 |
| `Ross_v_Federal_Trade_Commission_merits_2015-02-27.md` | 14, 35, 63 |
| `State_Water_Contractors_v_Jewell_Stewart_Jasper_Orchards_v_Jewell_merits_2015-06-27.md` | 12, 64, 91 |
| `T-Mobile_South_LLC_v_City_of_Roswell_merits_2015-01-14.md` | 12, 44 |
| `Taylor_v_Barkes_merits_2015-06-01.md` | 90 |
| `Teva_Pharmaceuticals_USA_Inc_v_Sandoz_Inc_merits_2015-01-20.md` | 14, 36, 54 |
| `Texas_Department_of_Housing_and_Community_Affairs_v_Inclusive_Communities_Project_Inc_merits_2015-06-25.md` | 10, 36, 61 |
| `The_Rawlings_Co_LLC_v_Wurtz_merits_2015-06-16.md` | 85 |
| `Tibble_v_Edison_International_merits_2015-05-18.md` | 68 |
| `United_States_ex_rel_Nathan_v_Takeda_Pharmaceuticals_North_America_Inc_merits_2015-01-17.md` | 12, 42 |
| `Warger_v_Shauers_merits_2014-12-09.md` | 12, 40 |
| `Wellness_International_Network_Ltd_v_Sharif_merits_2015-05-26.md` | 14, 107 |
| `West_Chelsea_Buildings_LLC_v_United_States_merits_2015-06-04.md` | 92 |
| `Whitfield_v_United_States_merits_2015-01-13.md` | 12, 40 |
| `Yates_v_United_States_merits_2015-02-25.md` | 14, 36, 60 |
| `Young_v_United_Parcel_Service_Inc_merits_2015-03-25.md` | 10, 87 |
| `Zivotofsky_v_Kerry_merits_2015-06-08.md` | 111 |

### F06 · Low · Christeson includes a verification narrative and its own storage path

`records/Christeson_v_Roper_merits_2015-01-20.md:101` recounts a chronology examination, roster and vote checks, projection matching and the Record's durable location. **Fix.** Retain the October 28 stay order, transmission rules, *Abdur’Rahman*, research cutoff and January 20 effective date. Delete the check narrative, handoff sentence and durable-location filename. The 8–1 summary reversal, the limited join, Thomas's preference for full briefing and argument, and the ten earlier counted leads have substantive support elsewhere in the Record.

### F07 · Low · Obergefell identifies its own file and describes assembly and projection checks

`records/Obergefell_v_Hodges_merits_2015-06-26.md:62,85,87` describes the public writing blocks and the reading slice, then identifies its own filename and the assembly and validation files. **Fix.** At line 62 retain the actual scope of each separate position and remove the final pointer. At line 85 cite the controlling earlier decisions and their joins directly. Remove line 87 in full. The participation and entering-law links at line 10 are included in F05.

### F08 · Low · Din mixes the surviving remand with a verification report

`records/Kerry_v_Din_merits_2015-06-26.md:132,134` refers to entering-law extracts, states its natural key and describes checks on the assignment, arithmetic, handoff and projection. **Fix.** At line 132 identify the earlier opinions directly while preserving the evidentiary limits on the consular officer's actual predicate and any danger from disclosure. At line 134 retain the limit on liability and the proceedings in the district court through the Ninth Circuit. Remove the verification heading and clauses, natural-key statement, assembly handoff and projection note. The Court retains no visa proceeding on its own docket.

### F09 · Low · Additional source and audit passages describe the checks performed

The following passages report file routing, assembly checks or verification beyond the substance of the evidence and the required Justice-specific audit annex. F02 covers the separate instruction in *Taylor*. The legal source, its actual limits, and the substance of each frozen commitment or reconciliation remain identifiable after the specified edits.

| File under `records/` | Lines | Exact fix |
|---|---|---|
| `Alec_L_v_McCarthy_merits_2015-03-30.md` | 50 | Remove the packet and calendar identification and the closing statement that checks the joins, mandate and publication fields. Keep the record below and cutoff. |
| `Ames_v_Nationwide_Mutual_Insurance_Co_merits_2015-05-01.md` | 73, 75, 77 | Use a sources heading, cite the March 25 *Young* decision directly and retain the cutoff. Delete the component and publication-field checks. |
| `Armstrong_v_Exceptional_Child_Center_Inc_merits_2015-03-31.md` | 55 | Delete the statement matching votes to the frozen commitments. Keep the limits on the waiver, cost evidence and stipulation. |
| `Black_v_United_States_merits_2015-06-04.md` | 97 | Identify the panel judgment, memorandum and verdict docket entry directly. State that the verdict sheet is unavailable and preserve the limit on any quantity finding. Remove the account of checking and searching. |
| `Brumfield_v_City_of_Chicago_merits_2015-02-24.md` | 54 | Delete the paragraph describing the neutral packet, reading slice and audit checks. Retain the direct judicial sources, research cutoff and any concrete limit on the historical comparison. |
| `Department_of_Homeland_Security_v_MacLean_merits_2015-01-21.md` | 52 | Delete the paragraph describing the neutral packet, reading slice and audit checks. Retain the direct judicial sources, research cutoff and any concrete limit on the historical comparison. |
| `Gelboim_v_Bank_of_America_Corp_merits_2015-01-21.md` | 48 | Delete the paragraph describing the neutral packet, reading slice and audit checks. Retain the direct judicial sources, research cutoff and any concrete limit on the historical comparison. |
| `Grady_v_North_Carolina_merits_2015-03-30.md` | 55 | Delete the final sentence reporting a check of the search holding, mandates and joins. Retain the sources, cutoff and absence of findings on reasonableness. |
| `Hana_Financial_Inc_v_Hana_Bank_merits_2015-01-21.md` | 50 | Delete the paragraph describing the neutral packet, reading slice and audit checks. Retain the direct judicial sources, research cutoff and any concrete limit on the historical comparison. |
| `Heffner_v_Murphy_merits_2015-05-01.md` | 18, 65, 69 | State the Chief’s judgment-only join directly. Use a sources heading and keep the cutoff. Remove the handoff and publication-field checks. |
| `Holt_v_Hobbs_merits_2015-01-20.md` | 56 | Delete the paragraph describing the neutral packet, reading slice and audit checks. Retain the direct judicial sources, research cutoff and any concrete limit on the historical comparison. |
| `Internal_Revenue_Service_v_Loving_merits_2015-04-25.md` | 49 | Remove the sentence reporting a check against the packet. Keep the actual statutory remedies, exceptions and cutoff. |
| `Joseph_v_United_States_merits_2015-04-21.md` | 10, 58, 60 | State participation directly and use an evidence heading. Cite the June 25 motion or its supported recitation. Preserve the precise limits on the conviction, charging and plea materials. Remove directions to the neutral material and source handoff. |
| `Mach_Mining_LLC_v_Equal_Employment_Opportunity_Commission_merits_2015-04-29.md` | 61, 63, 65 | Use a sources heading and the published date and authorities. Remove the reconciliation-file pointer and closing publication and arithmetic checks. |
| `MiniFrame_Ltd_v_Microsoft_Corp_merits_2015-02-09.md` | 54 | Delete the paragraph describing the neutral packet, reading slice and audit checks. Retain the direct judicial sources, research cutoff and any concrete limit on the historical comparison. |
| `Novell_Inc_v_Microsoft_Corp_merits_2015-01-23.md` | 51 | Delete the paragraph describing the neutral packet, reading slice and audit checks. Retain the direct judicial sources, research cutoff and any concrete limit on the historical comparison. |
| `Oneok_v_Learjet_merits_2015-04-21.md` | 47 | Remove the report of checking the defenses and tally. Preserve the two defenses, the untried questions and effective date wherever stated substantively. |
| `Reed_v_Town_of_Gilbert_merits_2015-06-18.md` | 58 | Replace the pointer to the numbered selection and preflight with the decisions and individual writings on which the comparison relies. |
| `Risen_v_United_States_merits_2015-05-01.md` | 56, 60 | Use a sources heading and retain the cutoff. Delete the component-check and publication-field sentences. |
| `Rodriguez_v_United_States_merits_2015-04-21.md` | 52 | State the absence of an appellate suspicion finding, the request for suppression and the conditional plea directly. Delete the description of checking the mandates. |
| `Teva_Pharmaceuticals_USA_Inc_v_Sandoz_Inc_merits_2015-01-20.md` | 52 | Delete the paragraph describing the neutral packet, reading slice and audit checks. Retain the direct judicial sources, research cutoff and any concrete limit on the historical comparison. |
| `United_States_v_Kwai_Fun_Wong_and_June_merits_2015-04-22.md` | 56 | Remove the arithmetic and docket-check sentence. Preserve the independent grounds, the distinct remands, the Justice-specific reconciliation and the effective date. |
| `Whitfield_v_United_States_merits_2015-01-13.md` | 32 | Give the correct docket, 13-9026, and identify the citation directly. Delete the verification and inventory-comparison wording. |
| `Williams_Yulee_v_Florida_Bar_merits_2015-04-29.md` | 14, 65, 67, 69 | Identify the law effective on April 29 directly. Use a sources heading. Retain the state judgment, evidence and cutoff. Remove the March projection and neutral-preflight pointers and the closing reconciliation and publication checks. |
| `Woods_v_Donald_merits_2015-03-30.md` | 43 | State the different reported durations with their evidentiary status and preserve the absence of a time threshold. Remove the final check of composition, submission, result and arithmetic. |

### F10 · Low · Record prose carries editorial-status wording

These passages describe the handling of an entry or attach an editorial qualification to a Justice. The judicial position and its ground can be stated directly.

| File under `records/` | Line | Exact fix |
|---|---|---|
| `Ames_v_Nationwide_Mutual_Insurance_Co_merits_2015-05-01.md` | 18 | Keep the statement that no fallback applies and remove the editorial-status qualifier. |
| `Brumfield_v_City_of_Chicago_merits_2015-02-24.md` | 38 | Refer directly to the Chief and the eight Associates who assume disability. |
| `Christeson_v_Roper_merits_2015-01-20.md` | 18 | Delete the sentence about clerical treatment. Preserve the expressly limited join, the remedy and the absence of fallback. |
| `Dart_Cherokee_Basin_Operating_Co_LLC_v_Owens_merits_2014-12-15.md` | 16 | State the absence of fallback directly. Delete the statement about amending the Chief’s position. |
| `Elonis_v_United_States_merits_2015-06-01.md` | 18 | Identify the Chief directly and retain his stated disposition on each count. |
| `Equal_Employment_Opportunity_Commission_v_Abercrombie_Fitch_Stores_Inc_merits_2015-06-01.md` | 14 | Remove the closing process-status sentence. Retain the actual legal and factual premises. |
| `Heffner_v_Murphy_merits_2015-05-01.md` | 18 | Remove the standalone editorial-status sentence. Preserve the Chief’s judgment-only join. |
| `Kerry_v_Din_merits_2015-06-26.md` | 105 | Remove the clerical-status qualification. Keep the scope of the Chief’s express positions and the absence of a conditional choice or fallback. |
| `Lopez_v_Smith_merits_2014-10-06.md` | 16 | Delete the final editorial-status sentence. The Chief’s vote, reasons, relief and absence of fallback are already stated. |
| `Mach_Mining_LLC_v_Equal_Employment_Opportunity_Commission_merits_2015-04-29.md` | 18 | Keep the absence of fallback and remove the editorial-status qualifier. |
| `Williams_Yulee_v_Florida_Bar_merits_2015-04-29.md` | 18 | Keep the stated facts, relief and absence of fallback. Remove the editorial-status qualifier. |

## Inventory, record identity and procedure

The inventory, scheduled manifest rows, ledger, continuity event table and neutral current-law entries each account for the same 117 judicial events through June 29, 2015. The ledger reproduces the caption, dated event and result of each Record. Each Record's fourth field and its corresponding ledger cell read `Original decision.` No noncase source was admitted. All eight runtime splits match their briefs. All eight Render Inputs contain the eleven public blocks from their Records without substantive drift, and the eight public renders contain one decision entry per event. F01 identifies the disagreement in the separate chunk metadata. No Record affirms by an equally divided Court.

The 43 captions marked **+** in `case-list.md` match the 43 manifest rows with the opening stage `Granted for merits review.` and the 43 corresponding grant descriptions in the opening `state/STANDING_STATE.md`. Each has a completed disposition and none carries forward. Every other scheduled matter likewise has a completed Court event. The manifest's calendar labels and supplied lower-court identifiers reconcile to the Records by caption and date. At lines 70, 79 and 91, *Risen*, *Sheehan* and *Silva-Trevino* each take the form of action stated by the Record, as the manifest explains at line 3.

The eleven unscheduled proceedings in `workspace/manifest.md:137–147` match `workspace/continuity.md:2472–2482` and `workspace/neutral-projection.md:2348–2358`. The ledger has no OT2014 event for those proceedings. Line 5 of each narrative projection dates the opening law to July 1, 2014, after 96 OT2013 events. Line 7 of each gives the current total of 117. *Holt* at line 12 and *Kwai Fun Wong and June* at line 10 recognize the January *Christeson* decision. *Silva-Trevino* recognizes the limited *Sheehan* action. F02 addresses *Taylor*'s attribution of reviewing authority. *Parkcentral* counts the *Obergefell* lead. No judicial Record describes a completed event as stopped or gives a final undecided status to *Christeson*, *Obergefell* or *Din*.

### Docket at the OT2015 opening

The carry-forward inquiry covers the following known matters, plus any other the Records leave open on the Court's own docket. The line in the middle column is in `close/STANDING_STATE.candidate.md`. The last column identifies the latest relevant judicial action. The stage in each listed row agrees with that action.

| Matter | Line | Stage and latest Record |
|---|---:|---|
| *Kansas v. Colorado*, No. 105, Original | 58 | The Special Master must complete the compensation accounting and submit a conforming decree. The March 9, 2009 costs decision resolves the cost exception and expressly preserves the compensation mandate (OT2008 Record, line 192). |
| *Nebraska v. Wyoming*, No. 108, Original | 59 | The Court reserves the remaining litigation costs for a further order (November 13, 2001 decree, line 1746). |
| *Medellín v. Texas*, No. 08-5573 | 60 | The petition for certiorari remains on the ordinary docket (August 5, 2008 Record, line 214). |
| *Center for Auto Safety v. Chrysler LLC*, No. 08-1513 | 61 | The petition remains pending after disposition of the sale-stay applications (June 9, 2009 Record, line 229). |
| *South Carolina v. North Carolina*, No. 138, Original | 62 | Apportionment and decree terms remain before the Special Master. Duke Energy and the Catawba River Water Supply Project intervene. Charlotte is excluded (January 20, 2010 Record, line 158). |
| *Alabama v. North Carolina*, No. 132, Original | 63 | The Court retains jurisdiction. The Master must take further submissions on Counts III–V, receive evidence if necessary and report to the Court (June 1, 2010 Record, line 126). |
| *Noriega v. Pastrana*, No. 09-35 | 64 | Judgment is deferred for a current return on custody and relief, an opportunity to respond, and any necessary findings for the Court (June 29, 2010 Record, line 127). |
| *Montana v. Wyoming*, No. 137, Original | 65 | New acreage, storage, groundwater diversions and the recommitted curtailment issue remain before the Master (May 2, 2011 Record, line 115). |
| *Leal Garcia v. Texas*, No. 11-5001 | 66 | Petition for certiorari pending (July 7, 2011 combined Record, line 288). |
| *Leal Garcia v. Thaler*, No. 11-5081 | 67 | Separate petition for certiorari pending (same Record, line 288). |
| *Unite Here Local 355 v. Mulhall*, No. 12-99 | 68 | The writ argued November 13, 2013 remains pending following the December 10, 2013 supplemental-briefing order (OT2013 Record, line 105). |
| *City and County of San Francisco v. Sheehan*, No. 13-1412 | 69 | Argued March 23, 2015. The May 18 dismissal leaves the Ninth Circuit's return of the City's Title II claim for further proceedings in place. Sergeant Reynolds's and Officer Holder's qualified-immunity question remains before the Court. The Record sets no reargument or return date (lines 8, 20, 56, 106). |

*Sheehan* is the sole addition to the closing docket. It has no opening §4 row and is outside the 43 grants. No proposal for the officers' question secured five of the eight participating Justices. The public disposition and both narrative workspace projections describe the pending question without publishing the Justices' division on it. Breyer took no part in *Sheehan* or *Commil USA v. Cisco Systems*.

*Kansas v. Nebraska and Colorado*, No. 126, Original, has an opening §4 row at `state/STANDING_STATE.md:60` and a completed February 24 event. The closing §4 table, lines 54–69, omits it. The Record at `records/Kansas_v_Nebraska_and_Colorado_original_2015-02-24.md:55,75,85,128` disposes of every exception, enters the $5.5 million decree, directs the accounting method and reserves jurisdiction to enforce the decree. The Compact Administration continues its ordinary work. No enforcement application, new reference, report due to the Court or other unresolved request appears in the Record. The omission therefore agrees with the adjudicated docket stage. Retained enforcement jurisdiction is expressly preserved in `workspace/continuity.md:2466` and `workspace/neutral-projection.md:2342`.

The remaining OT2014 mandates leave no additional proceeding awaiting this Court. *Christeson* sends the appointment of independent counsel below and ties the stay to transmission of judgment. *Silva-Trevino* leaves adjustment to the agency. The remands in *Glossip*, *Obergefell* and *Din* leave proceedings below. *Michigan* and *National Association of Convenience Stores* return matters to the reviewing court or agency. The closing docket contains no concluded case. The nine-member opening roster and seniority match `foundation/COURT_COMPOSITION.md:293–294`. Each of the thirteen allotments matches the order at lines 154–172. The personnel, allotments and standing referral practice continue from the OT2014 opening.

## Controlling law, votes and tracker cutoff

All three candidates use the same term, edition and cutoff. The wording “June 29, 2015, after all 117 completed OT2014 Court events.” appears at `close/HOLDINGS.candidate.md:4`, `close/STANDARDS_AND_TESTS.candidate.md:4` and `close/STANDING_STATE.candidate.md:5`. None appends an admitted-source clause. The Holdings volumes are synchronized at opening. The candidate navigation resolves at the intended publication locations. The five checker warnings concern statutory citations embedded in heading fragments at Holdings line 100502 and Standards lines 1555, 14077, 20813 and 27452. Each points to the intended legal heading. The three candidate files are present for the staged close.

The candidates distinguish a judgment from the reasons a majority joins. For the reasoned summary decisions in *Lopez v. Smith*, *Johnson v. City of Shelby*, *Carroll v. Carman*, *Glebe v. Frost*, *Christeson v. Roper*, *Grady v. North Carolina*, *Woods v. Donald* and *Taylor v. Barkes*, each entry rests on grounds sufficient for the action actually taken. In *Christeson*, eight vote for reversal and Thomas would hear the case on full briefing and argument. In *Risen*, the unanimous per curiam vacates only the testimonial portion of the Fourth Circuit's judgment and remands for dismissal of the subpoena dispute as moot. The treatment of *Kansas*, No. 126, follows its component rulings on the exceptions and the decree. The following limits are material to what carries forward.

| Decision | Controlling scope in Holdings and Standards |
|---|---|
| *Holder v. Silva-Trevino* | The June 1 unsigned order dismisses the writ as improvidently granted, without a public tally, opinion or separate writing. Neither candidate derives a holding from it. |
| *Sheehan* | Ginsburg explains the case-specific grounds for the 7–1 dismissal of the City's question. Stone-Zsela dissents. Holdings lines 16368–16384 preserve the Ninth Circuit disposition and leave the statutory merits and the officers' defense unresolved. Standards creates no rule from the dismissal. |
| *Kerry v. Din* | The four votes for Part II-B do not give it the force of a Court opinion. The three-Justice no-deprivation and two-Justice assumed-interest paths are likewise distinct. The candidates carry the five-Justice explanation-and-remedy rule (Holdings lines 88830–88862, Standards line 18617). |
| *Woods v. Donald* | The unsigned 5–4 ruling on the written submissions rejects the critical-stage basis for the writ. No further instruction commands a majority (Holdings lines 21078–21086, Standards lines 11201 and 11209). |
| *Guerrero v. United States* | The candidates preserve the common remand and the distinction between a protected location history and a statutory violation. Neither of the two additional remedial instructions receives five votes (Holdings line 52190 and following, Standards lines 12516 and 12528). |
| *Michigan v. EPA* | The duty to consider material costs in the threshold finding carries forward. Only Stone-Zsela calls for an enforceable timetable and retained appellate supervision (Holdings lines 38073 and 102253 and their entries, Standards line 26964). |
| *Obergefell v. Hodges* | Seven join equal protection on both questions. Six join each liberty holding. Roberts withholds both liberty parts. The Chief's separate sex-classification ground attracts no other join (Holdings lines 64668, 64672, 64682 and 64686, Standards lines 16119 and 29648). |

The candidates preserve the limits of assumptions, reservations and questions outside the grant. The named judgment coalitions, partial joins, separate writings and operative remedies reconcile across the opinion tables, Public Projections, renders and candidate law. The materially divergent positions in *Caulkett*, *Walker*, *Wellness*, *Davis v. Ayala*, *Glossip*, *Zivotofsky* and *Joseph* identify the changed legal premise or the different relief each Justice supports. For example, *Wellness* distinguishes six votes on consent from five for the remand instruction, and *Zivotofsky* distinguishes six votes on the passport from five on the consular report.

The opinion tables supply 106 counted signed leads. The eight summary per curiam decisions named above, *Risen*, *Sheehan*'s procedural explanation and the unsigned *Silva-Trevino* dismissal supply none. The final totals are Stone-Zsela 11, Scalia 11, Kennedy 13, Thomas 11, Ginsburg 12, Breyer 12, Roberts 12, Sotomayor 12 and Kagan 12. The check of the eight chunks gives no other discrepancy in the §8 counts, assigners or component pools. On January 20 *Christeson* precedes *Holt* and *Teva* and adds no lead. On February 27 *Klayman* sorts before *Ross*. *Klayman* correctly ends its count at *Yates*, and *Ross* correctly excludes the *Klayman* lead, which was unavailable at its assignment.

READY FOR CLOSE COMMIT: NO
