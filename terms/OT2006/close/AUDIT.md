# October Term 2006 close audit

Eight unresolved findings remain. October Term 2006 is not ready for the Close Commit. Two findings affect how the closing trackers state the law. The others concern Record chronology, historical departures, the public docket summary, a source-admission field and inventory links.

## Unresolved findings

Paths below are relative to `terms/OT2006/`.

### F-01 · High · The federal-observer rule sets the threshold too high

`close/STANDARDS_AND_TESTS.candidate.md:13259` requires qualifying complaints to show that voting rights are likely to be denied or abridged. The complaint-based branch of Voting Rights Act §8(a)(2)(A) turns on whether **efforts** to deny or abridge those rights are likely to occur. Such efforts can warrant observers even when they are unlikely to succeed. In the second sentence of line 13259, state that the Attorney General may certify receipt of meritorious written complaints from the listed sources that such efforts are likely to occur in the subdivision, under color of law and on the stated protected grounds. The separate necessity branch has its own trigger. The operative text is at `records/voting-rights-act-reauthorization-pub-l-109-246_enactment_2006-07-27.md:122–142`. [Pub. L. 109-246, §3(a)](https://www.govinfo.gov/content/pkg/PLAW-109publ246/html/PLAW-109publ246.htm)

### F-02 · Medium · The Washington amendment predates the Davenport holding

`close/HOLDINGS.candidate.md:52647` calls the May 11 amendment a modification of the federal holding dated June 14 at line 52636. Line 52655 lists the statute as later authority. Washington changed which general-treasury expenditures count as spending compulsory fees. The Court then upheld the former consent requirement and remanded. Move the sufficient-other-revenue condition, the May 11 effective date and the session-law citation into the existing transition field at line 52651. There, retain the state courts’ responsibility to determine the amendment’s effect on the teachers’ claims, the State’s penalty and the prospective injunction. Remove the two later-authority designations at lines 52647 and 52655. The distinction appears in `records/davenport-v-washington-education-association-washington-v-washington-education-association_merits_2007-06-14.md:28–36` and `close/STANDARDS_AND_TESTS.candidate.md:11740–11749`.

### F-03 · Medium · Three Records describe Watters as pending after judgment

`records/watters-v-wachovia-bank-na_merits_2007-04-17.md:2–3` and `workspace/ledger.md:39` place the 4–4 affirmance on April 17. The following internal passages describe the case as still under submission on April 18 or April 25.

| Record | Lines | Exact fix |
|---|---:|---|
| `records/gonzales-v-carhart-gonzales-v-planned-parenthood-federation-of-america-inc_merits_2007-04-18.md` | 89, 114 | Identify the completed equal-division affirmance and its lack of a controlling holding at both lines. At line 114 count three April 17 decisions. *Global Crossing* and *Zuni* are the two that supply controlling opinions. |
| `records/abdul-kabir-v-quarterman_merits_2007-04-25.md` | 125 | Replace the pending-status sentence with the April 17 affirmance and its lack of a controlling holding. |
| `records/smith-v-texas_merits_2007-04-25.md` | 134 | Replace the pending-status sentence with the April 17 affirmance and its lack of a controlling holding. |

### F-04 · Medium · Zuni omits the departure that changes the judgment

`records/zuni-public-school-district-no-89-v-department-of-education_merits_2007-04-17.md:107` accounts for the eight Associates’ votes. The annex lacks the required **Historical departure** line for the Court’s change from affirmance to reversal. Add that line after line 107 using the grounds at lines 3, 18, 34–36 and 90. The Chief Justice’s vote to count each local educational agency once gives that reading five votes and requires redetermination on remand. Alito’s historical vote gave the pupil-weighting position five votes to affirm. The eight sitting Associates retain their respective positions.

### F-05 · Medium · Ayers omits the disposition from its historical-departure entry

`records/ayers-v-belmontes_merits_2006-11-13.md:73` explains the State’s burden to prove that the sentencing error did not contribute to the death sentence. The entry omits why the historical reversal becomes a 5–4 affirmance of conditional penalty relief. Extend line 73 with the grounds at lines 3, 20 and 65–71. The Chief Justice finds a reasonable likelihood that the jury understood it could not give the mitigation evidence effect, and finds that the State fails to prove the error harmless. His vote joins the four Associates who support relief. Alito voted to reverse in the historical majority.

### F-06 · Low · The Kidd docket summary leaves the speech disposition ambiguous

`output/OT_2006CHUNK1.md:21` says the independent speech claim is “resolved for voters with a continuing stake.” A reader can take this to say the voters prevailed. The component judgment at line 1143 expressly affirms rejection of their claim, 9–0. The same disposition appears in `records/kidd-v-cox_merits_2007-01-29.md:3,115`, `render-inputs/OT_2006CHUNK1.md:1047` and `workspace/ledger.md:22`. Make the docket row identify the disposition of the claim separately from the qualification describing which voters have a continuing stake.

### F-07 · Low · The Washington source-admission field includes a processing note

`records/washington-agency-shop-fees-2007-ch-438_enactment_2007-05-11.md:4` appends processing information to the fixed source-admission field. `workspace/ledger.md:52` reproduces it. End the Record field immediately after `Original source admission.` and regenerate the matching ledger cell. The source’s effective date is recorded at line 2, and its scope and chronology are documented at lines 8–10.

### F-08 · Low · The supplied inventory links to two nonexistent tracker paths

Both links at `case-list.md:120` resolve under `terms/Holdings/`. In the supplied inventory, set the Holdings target to `../../state/HOLDINGS.md` and the Standards and Tests target to `../../state/STANDARDS_AND_TESTS.md`. Both destination files exist.

## Verified close checks

| Check | Result |
|---|---|
| Inventory and public decisions | The manifest accounts for all 81 scheduled judicial events. The ledger contains their 81 Decision Records and both Admitted Source Records in effective-date and case-name order. The six Render Inputs reproduce the corresponding Public Projections exactly. All six public renders are present. The vote, participation and opinion-join checks reconcile across the decisions, including component judgments and partial joins. F-06 concerns the wording of one docket summary. |
| Nonprecedential dispositions | *Watters* affirms the Sixth Circuit by equal division on April 17. *Credit Suisse Securities (USA) LLC v. Billing* affirms the Second Circuit by equal division on June 18. *Roper v. Weaver* dismisses the writ as improvidently granted on May 21. No Holdings or Standards and Tests entry rests on any of the three. |
| Voting Rights Act reauthorization | The July 27, 2006 Admitted Source Record appears at that date in `workspace/manifest.md:11`, `workspace/ledger.md:7`, `workspace/continuity.md:13,183` and `workspace/neutral-projection.md:15`. Holdings records the effect on *Bossier Parish* and *Georgia v. Ashcroft*. Standards and Tests carries the renewal periods, preclearance rules, observer provisions, language-assistance provisions and litigation expenses. F-01 identifies the deficient observer trigger. |
| Washington agency-fee amendment | The May 11, 2007 Admitted Source Record appears at that date in `workspace/manifest.md:12`, `workspace/ledger.md:52`, `workspace/continuity.md:103,1018` and `workspace/neutral-projection.md:850`. Standards and Tests preserves the general-treasury rule, its effective date and the questions of state law on remand. F-02 identifies its placement in Holdings. |
| Opinion counts and assignments | For chunks 1, 2 and 6, the applicable counts, eligible authors, pools and selections agree with §8 when the counted authors are taken from the earlier Records’ opinion tables. |
| Publication and carry-forward | The three candidates share a cutoff of June 28, 2007. The Holdings candidate separates into 23 doctrinal volumes that reconstruct the continuous register exactly, and the candidate links and anchors resolve at their publication paths. The six runtime splits pass the freshness check. The term checker reports zero warnings. Standing State carries the opening roster, thirteen circuit allotments, the referral practice and the three undated original actions at the stages in `workspace/manifest.md:104–106` and `close/STANDING_STATE.candidate.md:58–60`. |

READY FOR CLOSE COMMIT: NO
