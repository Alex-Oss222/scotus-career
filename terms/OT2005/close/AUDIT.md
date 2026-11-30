# October Term 2005 close audit

**November 29, 2026 · Close Commit blocked**

Seven findings remain open. The term checker passed with zero warnings. Separate checks found an unsynchronized Holdings cutoff, incomplete statutory summaries, stale chronology, Record metadata defects and a broken working-copy link. Under the [close protocol](../../../AGENTS.md#close-protocol), the fresh review of legal substance begins after the deterministic checks pass. It remains pending, including the merits of the recorded historical departures.

## Checks completed

| Check | Result |
|---|---|
| Inventory and dates | The 106 scheduled matters have 106 judicial Records and 106 public entries across eight chunks. The other four Records admit two enactments, the January 31 succession and the February 1 allotments. All 110 ledger rows agree with their source metadata in effective-date and case-name order. The dated reading sets preserve a common baseline for the December 7 and June 22 groups that cross chunk boundaries. |
| Public handoffs | All eight approved brief splits are current. All 24 paired neutral, commitment and reconciliation files in runtime and freeze agree byte-for-byte. All 106 eleven-block handoffs match the output of the text generator. The Marshall Record has a lone LF at a blank line inside the projection. The generator normalizes that line ending in chunk 5 and preserves every line of text. Each render has one opening, closing and divider per event. The supplied dates, dockets, routes and disclosure limits reconcile. |
| Participation and opinions | The named sides, vote totals and opinion joins reconcile across the 106 entries, including the two decrees with no published tally, the equal division in *LabCorp* and the component divisions in *LULAC*. Participation follows the January 31 transition, the applicable arguments or rearguments, and recorded nonparticipation. The 91 signed plenary decisions generate 92 author credits because Stevens and Roberts delivered separate lead portions in *LULAC*. The recorded running counts and eligible-author pools reconcile. |
| Candidate contents and navigation | The 150 new Holdings case headings account for 105 judicial events. The equally divided *LabCorp* decision supplies no holding. All 116 new Standards-to-Holdings links reach their named case and component, and the opening tracker anchors survive. The Holdings candidate round-trips through the 23 doctrinal areas. The local file and fragment check found the working-copy exception in F7. It honored the stated treatment of frozen and entering-law navigation and the direction on repository URLs. |
| Continuity and carry-forward | The 63 published separate-position entries agree between the two workspace projections. The OT2006 candidate carries Kansas v. Colorado for the compensation decree, Nebraska v. Wyoming for costs, and Kansas v. Nebraska for the Master's model-certification report. Alaska and Arizona have final decrees. The next-term roster and all 13 circuit allotments match the governing transition. |
| Provenance and staging | The authorized checker examined the opening Holdings volumes, eight brief splits, 106 inventory rows, 110 Records, eight generated inputs and eight renders. Its initial history-reference scan covered 113 Record and close files and found no commit references requiring lookup. The close directory contained the three current candidates and its placeholder before this audit. Publication, dossier, indexes and candidate removal belong to the Commit pass. |

## Unresolved findings

### F1 · High · The Holdings candidate declares the prior term's cutoff

[HOLDINGS.candidate.md](HOLDINGS.candidate.md), lines 3–5, identifies OT2004, June 27, 2005 and the November 23 edition, although the entries extend through June 29, 2006. Publishing this header would give the three trackers different effective dates.

**Exact fix.** Copy lines 3–5 of [STANDARDS_AND_TESTS.candidate.md](STANDARDS_AND_TESTS.candidate.md) over Holdings lines 3–5. Compare the three resulting field values with [STANDING_STATE.candidate.md](STANDING_STATE.candidate.md), lines 4–6. All three must say OT2005, June 29, 2006 after 106 completed Court events and four admitted sources, and November 29, 2026.

### F2 · Medium · Four completed manifest rows still describe prior decisions as unsettled

Replace only the final dependency cell in each of the following rows of [workspace/manifest.md](../workspace/manifest.md). The manifest's line 5 defines the reference point as the law effective before each event.

| Line and event | Replacement dependency |
|---|---|
| 65 · Day | Evans v. Chavis, decided January 10, governs the reasonableness of California collateral-review intervals. Day separately presents judicial assertion of Florida's unpleaded limitations defense. [Day Record, line 10](../records/day-v-mcdonough_merits_2006-04-25.md) |
| 91 · Kircher | Merrill Lynch v. Dabit, decided March 21, governs any preserved SLUSA defense in state court. It supplies no federal appellate jurisdiction to review the remand. [Kircher Record, line 26](../records/kircher-v-putnam-funds-trust_merits_2006-06-15.md) |
| 109 · Randall | Wisconsin Right to Life, decided January 23, permits an as-applied challenge involving corporate issue advertising. Randall concerns candidate expenditure and donor contribution limits. McConnell supplies the entering protections for genuine independent issue advocacy. [Randall Record, line 8](../records/randall-v-sorrell_merits_2006-06-26.md) |
| 114 · Beard | Woodford v. Ngo, decided June 22, requires proper exhaustion of available administrative remedies. The granted question and record in Beard present no exhaustion defense. [Beard Record, line 8](../records/beard-v-banks_merits_2006-06-28.md) |

### F3 · High · Both enactment summaries omit the jurisdiction withdrawal and the transition rule

The two dated Detainee Treatment Act entries begin with subsection (e)(2) and end with subsection (g). They omit (e)(1), which addresses both habeas applications and other detention-related actions against the United States or its agents. For the latter, the alien must be in military custody or the D.C. Circuit must have made the prescribed determination of proper detention. The withdrawal is subject to the review the Act preserves. Subsection (h)(2) expressly names (e)(2) and (e)(3) when it addresses pending claims. The distinction matters to the later *Hamdan* decision.

**Exact fix.** For each enactment, insert its own *Public Action* paragraph before the (e)(2) summary and its own *Procedure After Action* paragraph after the (g) summary at each location below. In the manifest, retain the dated Record link at the head of the entry. Copy the paragraphs from the source Record with a script. Keep *Hamdan*'s construction at its June 29 effective date.

| Enactment and source paragraphs, by line | [Manifest](../workspace/manifest.md), first and last paragraphs | [Continuity](../workspace/continuity.md), first and last paragraphs | [Neutral projection](../workspace/neutral-projection.md), first and last paragraphs |
|---|---:|---:|---:|
| [Pub. L. 109-148, §1005](../records/detainee-treatment-act-pub-l-109-148-section-1005_enactment_2005-12-30.md), lines 96 and 128 | 139, 143 | 321, 325 | 73, 77 |
| [Pub. L. 109-163, §1405](../records/detainee-treatment-act-pub-l-109-163-section-1405_enactment_2006-01-06.md), lines 98 and 130 | 145, 149 | 329, 333 | 81, 85 |

### F4 · Low · Two table headings attribute OT2005 decrees to OT2004

The original-action tables describe Alaska's January 23 decree and Arizona's March 27 decree under a column labeled as their carried-in stage. In [workspace/continuity.md](../workspace/continuity.md), line 2582, and [workspace/neutral-projection.md](../workspace/neutral-projection.md), line 1763, replace the second column heading `Stage carried from OT2004` with `Stage at OT2005 close`. The five rows already state the closing stages.

### F5 · Medium · The lineage field has a nonstandard value in 75 Records

The discrepancy affects 73 judicial Records and two enactments. The checker tests for the field's presence. The [Record convention](../../../AGENTS.md#rules-that-never-bend) also prescribes its literal value. The ledger reproduces the current source values.

**Exact fix.** Replace the whole of line 4 in every judicial Record listed below with `**Version / lineage:** Original decision.`. In the two rows marked “enactment,” use `**Version / lineage:** Original source admission.`. Then run `python tools/rebuild_ledger.py OT2005 --no-history` to refresh the corresponding [ledger](../workspace/ledger.md) rows. The list is in ledger order. All line numbers refer to the files as audited.

| Record | Record line | Ledger line |
|---|---:|---:|
| [United_States_v_Ickes_merits_2005-12-07.md](../records/United_States_v_Ickes_merits_2005-12-07.md) | 4 | 21 |
| [detainee-treatment-act-pub-l-109-148-section-1005_enactment_2005-12-30.md](../records/detainee-treatment-act-pub-l-109-148-section-1005_enactment_2005-12-30.md) · enactment | 4 | 22 |
| [detainee-treatment-act-pub-l-109-163-section-1405_enactment_2006-01-06.md](../records/detainee-treatment-act-pub-l-109-163-section-1405_enactment_2006-01-06.md) · enactment | 4 | 23 |
| [United_States_v_Georgia_merits_2006-01-10.md](../records/United_States_v_Georgia_merits_2006-01-10.md) | 4 | 25 |
| [Volvo_Trucks_North_America_Inc_v_Reeder_Simco_GMC_Inc_merits_2006-01-10.md](../records/Volvo_Trucks_North_America_Inc_v_Reeder_Simco_GMC_Inc_merits_2006-01-10.md) | 4 | 26 |
| [Brown_v_Sanders_merits_2006-01-11.md](../records/Brown_v_Sanders_merits_2006-01-11.md) | 4 | 27 |
| [entergy-services-v-ferc_merits_2006-01-17.md](../records/entergy-services-v-ferc_merits_2006-01-17.md) | 4 | 28 |
| [gonzales-v-oregon_merits_2006-01-17.md](../records/gonzales-v-oregon_merits_2006-01-17.md) | 4 | 29 |
| [wachovia-bank-v-schmidt_merits_2006-01-17.md](../records/wachovia-bank-v-schmidt_merits_2006-01-17.md) | 4 | 30 |
| [ayotte-v-planned-parenthood-of-northern-new-england_merits_2006-01-18.md](../records/ayotte-v-planned-parenthood-of-northern-new-england_merits_2006-01-18.md) | 4 | 31 |
| [rice-v-collins_merits_2006-01-18.md](../records/rice-v-collins_merits_2006-01-18.md) | 4 | 32 |
| [Will_v_Hallock_merits_2006-01-18.md](../records/Will_v_Hallock_merits_2006-01-18.md) | 4 | 33 |
| [Alaska_v_United_States_decree_2006-01-23.md](../records/Alaska_v_United_States_decree_2006-01-23.md) | 4 | 34 |
| [Central_Virginia_Community_College_v_Katz_merits_2006-01-23.md](../records/Central_Virginia_Community_College_v_Katz_merits_2006-01-23.md) | 4 | 35 |
| [Wisconsin_Right_to_Life_Inc_v_Federal_Election_Commission_merits_2006-01-23.md](../records/Wisconsin_Right_to_Life_Inc_v_Federal_Election_Commission_merits_2006-01-23.md) | 4 | 37 |
| [sarhank-group-v-oracle-corp_merits_2006-03-21.md](../records/sarhank-group-v-oracle-corp_merits_2006-03-21.md) | 4 | 55 |
| [georgia-v-randolph_merits_2006-03-22.md](../records/georgia-v-randolph_merits_2006-03-22.md) | 4 | 57 |
| [arizona-v-california_decree_2006-03-27.md](../records/arizona-v-california_decree_2006-03-27.md) | 4 | 58 |
| [comfort-v-lynn-school-committee_merits_2006-03-27.md](../records/comfort-v-lynn-school-committee_merits_2006-03-27.md) | 4 | 59 |
| [warner-lambert-co-v-united-states_merits_2006-04-17.md](../records/warner-lambert-co-v-united-states_merits_2006-04-17.md) | 4 | 61 |
| [salinas-v-united-states_merits_2006-04-24.md](../records/salinas-v-united-states_merits_2006-04-24.md) | 4 | 62 |
| [seegars-v-gonzales_merits_2006-04-24.md](../records/seegars-v-gonzales_merits_2006-04-24.md) | 4 | 63 |
| [american-jewish-congress-v-corporation-for-national-and-community-service_merits_2006-04-25.md](../records/american-jewish-congress-v-corporation-for-national-and-community-service_merits_2006-04-25.md) | 4 | 64 |
| [day-v-mcdonough_merits_2006-04-25.md](../records/day-v-mcdonough_merits_2006-04-25.md) | 4 | 65 |
| [northern-insurance-co-of-new-york-v-chatham-county_merits_2006-04-25.md](../records/northern-insurance-co-of-new-york-v-chatham-county_merits_2006-04-25.md) | 4 | 66 |
| [estate-of-strangi-v-commissioner_merits_2006-04-26.md](../records/estate-of-strangi-v-commissioner_merits_2006-04-26.md) | 4 | 67 |
| [hartman-v-moore_merits_2006-04-26.md](../records/hartman-v-moore_merits_2006-04-26.md) | 4 | 68 |
| [jones-v-flowers_merits_2006-04-26.md](../records/jones-v-flowers_merits_2006-04-26.md) | 4 | 69 |
| [arkansas-department-of-health-and-human-services-v-ahlborn_merits_2006-05-01.md](../records/arkansas-department-of-health-and-human-services-v-ahlborn_merits_2006-05-01.md) | 4 | 70 |
| [holmes-v-south-carolina_merits_2006-05-01.md](../records/holmes-v-south-carolina_merits_2006-05-01.md) | 4 | 71 |
| [in-re-metromedia-fiber-network-inc_merits_2006-05-01.md](../records/in-re-metromedia-fiber-network-inc_merits_2006-05-01.md) | 4 | 72 |
| [marshall-v-marshall_merits_2006-05-01.md](../records/marshall-v-marshall_merits_2006-05-01.md) | 4 | 73 |
| [daimlerchrysler-corp-v-cuno_merits_2006-05-15.md](../records/daimlerchrysler-corp-v-cuno_merits_2006-05-15.md) | 4 | 74 |
| [ebay-inc-v-mercexchange-l-l-c_merits_2006-05-15.md](../records/ebay-inc-v-mercexchange-l-l-c_merits_2006-05-15.md) | 4 | 75 |
| [johnson-v-governor-of-florida_merits_2006-05-15.md](../records/johnson-v-governor-of-florida_merits_2006-05-15.md) | 4 | 76 |
| [s-d-warren-co-v-maine-board-of-environmental-protection_merits_2006-05-15.md](../records/s-d-warren-co-v-maine-board-of-environmental-protection_merits_2006-05-15.md) | 4 | 77 |
| [sereboff-v-mid-atlantic-medical-services-inc_merits_2006-05-15.md](../records/sereboff-v-mid-atlantic-medical-services-inc_merits_2006-05-15.md) | 4 | 78 |
| [brigham-city-v-stuart_merits_2006-05-22.md](../records/brigham-city-v-stuart_merits_2006-05-22.md) | 4 | 79 |
| [hosty-v-carter_merits_2006-05-22.md](../records/hosty-v-carter_merits_2006-05-22.md) | 4 | 80 |
| [garcetti-v-ceballos_merits_2006-05-30.md](../records/garcetti-v-ceballos_merits_2006-05-30.md) | 4 | 81 |
| [anza-v-ideal-steel-supply-corp_merits_2006-06-05.md](../records/anza-v-ideal-steel-supply-corp_merits_2006-06-05.md) | 4 | 82 |
| [mohawk-industries-inc-v-williams_merits_2006-06-05.md](../records/mohawk-industries-inc-v-williams_merits_2006-06-05.md) | 4 | 83 |
| [smith-v-central-arizona-water-conservation-district_merits_2006-06-05.md](../records/smith-v-central-arizona-water-conservation-district_merits_2006-06-05.md) | 4 | 84 |
| [whitman-v-department-of-transportation_merits_2006-06-05.md](../records/whitman-v-department-of-transportation_merits_2006-06-05.md) | 4 | 85 |
| [zedner-v-united-states_merits_2006-06-05.md](../records/zedner-v-united-states_merits_2006-06-05.md) | 4 | 86 |
| [hill-v-mcdonough_merits_2006-06-12.md](../records/hill-v-mcdonough_merits_2006-06-12.md) | 4 | 87 |
| [house-v-bell_merits_2006-06-12.md](../records/house-v-bell_merits_2006-06-12.md) | 4 | 88 |
| [united-states-v-betancourt_merits_2006-06-12.md](../records/united-states-v-betancourt_merits_2006-06-12.md) | 4 | 89 |
| [empire-healthchoice-assurance-inc-v-mcveigh_merits_2006-06-15.md](../records/empire-healthchoice-assurance-inc-v-mcveigh_merits_2006-06-15.md) | 4 | 90 |
| [howard-delivery-service-inc-v-zurich-american-insurance-co_merits_2006-06-15.md](../records/howard-delivery-service-inc-v-zurich-american-insurance-co_merits_2006-06-15.md) | 4 | 91 |
| [hudson-v-michigan_merits_2006-06-15.md](../records/hudson-v-michigan_merits_2006-06-15.md) | 4 | 92 |
| [kehoe-v-fidelity-federal-bank-trust_merits_2006-06-15.md](../records/kehoe-v-fidelity-federal-bank-trust_merits_2006-06-15.md) | 4 | 93 |
| [kircher-v-putnam-funds-trust_merits_2006-06-15.md](../records/kircher-v-putnam-funds-trust_merits_2006-06-15.md) | 4 | 94 |
| [bennett-v-hendrix_merits_2006-06-19.md](../records/bennett-v-hendrix_merits_2006-06-19.md) | 4 | 95 |
| [davis-v-washington_merits_2006-06-19.md](../records/davis-v-washington_merits_2006-06-19.md) | 4 | 96 |
| [rapanos-v-united-states_merits_2006-06-19.md](../records/rapanos-v-united-states_merits_2006-06-19.md) | 4 | 97 |
| [samson-v-california_merits_2006-06-19.md](../records/samson-v-california_merits_2006-06-19.md) | 4 | 98 |
| [youngblood-v-west-virginia_merits_2006-06-19.md](../records/youngblood-v-west-virginia_merits_2006-06-19.md) | 4 | 99 |
| [burlington-northern-santa-fe-railway-co-v-white_merits_2006-06-22.md](../records/burlington-northern-santa-fe-railway-co-v-white_merits_2006-06-22.md) | 4 | 100 |
| [dixon-v-united-states_merits_2006-06-22.md](../records/dixon-v-united-states_merits_2006-06-22.md) | 4 | 101 |
| [fernandez-vargas-v-gonzales_merits_2006-06-22.md](../records/fernandez-vargas-v-gonzales_merits_2006-06-22.md) | 4 | 102 |
| [laboratory-corp-of-america-holdings-v-metabolite-laboratories-inc_merits_2006-06-22.md](../records/laboratory-corp-of-america-holdings-v-metabolite-laboratories-inc_merits_2006-06-22.md) | 4 | 103 |
| [o-connor-v-washburn-university_merits_2006-06-22.md](../records/o-connor-v-washburn-university_merits_2006-06-22.md) | 4 | 104 |
| [woodford-v-ngo_merits_2006-06-22.md](../records/woodford-v-ngo_merits_2006-06-22.md) | 4 | 105 |
| [arlington-central-school-district-board-of-education-v-murphy_merits_2006-06-26.md](../records/arlington-central-school-district-board-of-education-v-murphy_merits_2006-06-26.md) | 4 | 106 |
| [in-re-owens-corning_merits_2006-06-26.md](../records/in-re-owens-corning_merits_2006-06-26.md) | 4 | 107 |
| [kansas-v-marsh_merits_2006-06-26.md](../records/kansas-v-marsh_merits_2006-06-26.md) | 4 | 108 |
| [randall-v-sorrell_merits_2006-06-26.md](../records/randall-v-sorrell_merits_2006-06-26.md) | 4 | 109 |
| [united-states-v-gonzalez-lopez_merits_2006-06-26.md](../records/united-states-v-gonzalez-lopez_merits_2006-06-26.md) | 4 | 110 |
| [washington-v-recuenco_merits_2006-06-26.md](../records/washington-v-recuenco_merits_2006-06-26.md) | 4 | 111 |
| [beard-v-banks_merits_2006-06-28.md](../records/beard-v-banks_merits_2006-06-28.md) | 4 | 112 |
| [league-of-united-latin-american-citizens-v-perry_merits_2006-06-28.md](../records/league-of-united-latin-american-citizens-v-perry_merits_2006-06-28.md) | 4 | 113 |
| [sanchez-llamas-v-oregon_merits_2006-06-28.md](../records/sanchez-llamas-v-oregon_merits_2006-06-28.md) | 4 | 114 |
| [clark-v-arizona_merits_2006-06-29.md](../records/clark-v-arizona_merits_2006-06-29.md) | 4 | 115 |
| [hamdan-v-rumsfeld_merits_2006-06-29.md](../records/hamdan-v-rumsfeld_merits_2006-06-29.md) | 4 | 116 |

### F6 · Low · Seven internal Record headings carry approval or revision labels

The cited labels describe the status of the position supplied to assembly. The Record can identify the position, discretion, joins and reconciliation directly. These edits implement the Record convention while preserving the documented limit on wording changes.

| Record and line | Exact fix |
|---|---|
| [ayotte-v-planned-parenthood-of-northern-new-england_merits_2006-01-18.md](../records/ayotte-v-planned-parenthood-of-northern-new-england_merits_2006-01-18.md), lines 14 and 16 | In the line 14 heading delete the word `approved` and its following space. Replace the first sentence on line 16 with `Section II permits nonmaterial wording changes.` |
| [entergy-services-v-ferc_merits_2006-01-17.md](../records/entergy-services-v-ferc_merits_2006-01-17.md), lines 14 and 16 | In the line 14 heading delete the word `approved` and its following space. Replace the first sentence on line 16 with `Section II permits nonmaterial wording changes.` |
| [gonzales-v-oregon_merits_2006-01-17.md](../records/gonzales-v-oregon_merits_2006-01-17.md), lines 14 and 16 | In the line 14 heading delete the word `approved` and its following space. Replace the first sentence on line 16 with `Section II permits nonmaterial wording changes.` |
| [rice-v-collins_merits_2006-01-18.md](../records/rice-v-collins_merits_2006-01-18.md), lines 14 and 16 | In the line 14 heading delete the word `approved` and its following space. Replace the first sentence on line 16 with `Section II permits nonmaterial wording changes.` |
| [wachovia-bank-v-schmidt_merits_2006-01-17.md](../records/wachovia-bank-v-schmidt_merits_2006-01-17.md), lines 14 and 16 | In the line 14 heading delete the word `approved` and its following space. Replace the first sentence on line 16 with `Section II permits nonmaterial wording changes.` |
| [Volvo Trucks](../records/Volvo_Trucks_North_America_Inc_v_Reeder_Simco_GMC_Inc_merits_2006-01-10.md), line 24 | Use the heading `### Joins and historical reconciliation`. |
| [Warner-Lambert](../records/warner-lambert-co-v-united-states_merits_2006-04-17.md), line 42 | Use the heading `### Chief Justice’s position and final compatibility`. |

### F7 · Low · The runtime Garcetti commitment points to a missing local file

In [runtime/OT_2005CHUNK6_COMMITMENTS.md](../runtime/OT_2005CHUNK6_COMMITMENTS.md), line 160, the preflight link resolves beside the runtime commitment. That filename exists in entering-law and freeze. The runtime commitment matches its frozen counterpart byte-for-byte.

**Exact fix.** Generate `runtime/OT_2005CHUNK6_GARCETTI_PREFLIGHT.md` as a one-link navigation file pointing to `../entering-law/OT_2005CHUNK6_GARCETTI_PREFLIGHT.md`. The latter contains the full preflight with its three relative target files in the same directory. This repairs the working-copy link while preserving the frozen handoff and the matching runtime commitment.

## Disposition

After F1–F7 are repaired, rerun the deterministic checks. A fresh audit must then review the votes and coalitions on their legal grounds, controlling and separate propositions, precedent treatment, remedies, continuity and Justice-specific departures before certifying the close.

READY FOR CLOSE COMMIT: NO
