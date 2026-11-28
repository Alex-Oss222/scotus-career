# OT[year] case index

[The recommended layout for `terms/OT[year]/case-list.md`: the OT1994 case index (`terms/OT1994/case-list.md`) with an Area of law column added. A supplied case list is saved as supplied; `tools/case_list.py` reads this layout and the later ones by column name, with the Chunk cell as a number or an OT_[year]CHUNK[n] label.]

Bracketed text is instruction or placeholder text and does not appear in a completed case index.

**+ = one of the [number] expressly listed simulated grants.** For those entries, the docket shown is [simulation-assigned under the user’s instruction | the lower court’s own docket]; it is not a historical Supreme Court identifier. Stone approval status is stated separately in Section II.

[Total] matters: [count] MERITS[ and [count] ORIGINAL]; [number] chunks ([size] each in chunks 1–[n], [size] in chunk [last]). Listed applications and petition-stage events: [list, or none]. The comprehensive supplied list controls membership[, with [matter] excluded]. Consolidated companions count once.

| No. | Chunk | Caption | Docket(s) | Event date | Event type | Category | Area of law |
|---:|---:|---|---|---|---|---|---|
| 1 | 1 | [Caption] | [Docket] | [YYYY-MM-DD] | Merits decision | MERITS | [Field — question presented] |
| 2 | 1 | [Caption] / [Companion caption] | [Docket]; [Docket] | [YYYY-MM-DD] | Merits decision | MERITS | [Field — question presented] |
| 3 | 1 | [Caption] + | [Docket] | [YYYY-MM-DD] | Merits decision | MERITS | [Field — question presented] |

| No. | Chunk | Caption | Docket(s) | Event date | Event type | Category | Area of law |
|---:|---:|---|---|---|---|---|---|
| 4 | 2 | [Caption] | [Docket] | [YYYY-MM-DD] | Per curiam decision after merits submission | MERITS | [Field — question presented] |
| 5 | 2 | [State] v. [State] | [Number], Original | [YYYY-MM-DD] | Original proceeding: exceptions to Special Master report | ORIGINAL | [Field — question presented] |

[Each chunk has its own table, separated from the next by a blank line and repeating the header row. One row per matter in date order, keeping the supplied order for the same date. Captions without italics; companions joined by " / " and their dockets by "; "; a simulated grant ends with " +" and is a Merits decision. Dates as YYYY-MM-DD. Area of law names the field and the question, not the outcome. No pipe character inside a cell.]

[Docket notes, only where needed. When + entries carry simulation-assigned dockets: Lower-court docket numbers remain separate.] Stone approval status and remaining scope limits are stated in each chunk brief’s own Section II and neutral packet. The entering baseline is the completed OT[prior year] [Holdings](../../state/HOLDINGS.md), [Standards and Tests](../../state/STANDARDS_AND_TESTS.md), and [Standing State](../../state/STANDING_STATE.md), incorporating all [number] matters through [last decision date of the prior term], with the Court’s setting governed by [Court Composition](../../foundation/COURT_COMPOSITION.md). OT[year] is open; see the [validated workspace manifest](workspace/manifest.md). [Until the term is opened, write instead: OT[year] has not yet been opened. Once it is closed: OT[year] is closed; see the [validated workspace manifest](workspace/manifest.md).] No prepared position or prospective same-term dependency is a Court decision.
