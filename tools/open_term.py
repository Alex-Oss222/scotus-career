#!/usr/bin/env python3
"""Create the four-file term workspace scaffold from the case-list inventory."""
from __future__ import annotations
import argparse
import re
from pathlib import Path

ROW = re.compile(r"^\|\s*(OT_\d{4}CHUNK\d+)\s*\|\s*(.*?)\s*\|\s*(.*?)\s*\|\s*(\d{4}-\d{2}-\d{2})\s*\|\s*(.*?)\s*\|\s*(.*?)\s*\|\s*$")
# Chronological case-index form: | No. | chunk | caption | docket(s) | date | event type | category | [area of law] |
# The chunk cell is a bare number (OT1993-OT1998) or a full OT_yyyyCHUNKn label (OT2003 forward); a label naming
# another term's year is refused.
INDEX_ROW = re.compile(r"^\|\s*\d+\s*\|\s*(?:OT_(\d{4})CHUNK)?(\d+)\s*\|\s*([^|]*?)\s*\|\s*([^|]*?)\s*\|\s*(\d{4}-\d{2}-\d{2})\s*\|\s*([^|]*?)\s*\|\s*([^|]*?)\s*\|(?:[^|]*\|)?\s*$")
# Stable-ID case-index form (OT1995+): | Seq | OTyyyy-nnn | [Chunk n](...) | caption | citation | docket(s) | date | category | event type | area of law |
STABLE_ID_ROW = re.compile(r"^\|\s*\d+\s*\|\s*OT\d{4}-\d+\s*\|\s*\[Chunk\s+(\d+)\]\([^)]*\)\s*\|\s*(.*?)\s*\|\s*(.*?)\s*\|\s*(.*?)\s*\|\s*(\d{4}-\d{2}-\d{2})\s*\|\s*(.*?)\s*\|\s*(.*?)\s*\|\s*(.*?)\s*\|\s*$")
# Any inventory-table row (numbered first cell or chunk label), readable date or not; used to reject a partial
# parse. The closed OT1999-OT2002 case lists use one-off layouts (date-basis text or columns, a position-status
# column, no chunk column); they are refused rather than guessed, and those terms are not reopened.
CANDIDATE = re.compile(r"^\|\s*(?:\d+[A-Za-z]?\.?|OT_\d{4}CHUNK\d+)\s*\|")

def parse_row(line: str, year: str):
    m = ROW.match(line)
    if m:
        chunk, case, citation, date, date_status, matter_type = m.groups()
        return (date, chunk, case, citation, matter_type, date_status)
    m = INDEX_ROW.match(line)
    if m:
        label_year, n, case, dockets, date, event_type, category = m.groups()
        if label_year and label_year != year:
            return None
        return (date, f"OT_{year}CHUNK{n}", case, dockets, category, event_type)
    m = STABLE_ID_ROW.match(line)
    if m:
        n, case, citation, dockets, date, category, event_type, _area = m.groups()
        return (date, f"OT_{year}CHUNK{n}", case, f"{citation}; {dockets}", category, event_type)
    return None

def read_inventory(path: Path, year: str):
    lines = path.read_text(encoding="utf-8").splitlines()
    rows = [row for line in lines if (row := parse_row(line, year))]
    unparsed = [line for line in lines if CANDIDATE.match(line) and not parse_row(line, year)]
    if not rows or unparsed:
        raise SystemExit(f"{path}: parsed {len(rows)} inventory rows; unparsed: {unparsed[:3]}")
    # Stable sort by date only: the case list's own order controls same-day ties.
    return sorted(rows, key=lambda r: r[0])

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("term", help="OT1993")
    ap.add_argument("--root", type=Path, default=Path(__file__).resolve().parents[1])
    ap.add_argument("--force", action="store_true")
    args = ap.parse_args()
    root = args.root.resolve()
    term = root / "terms" / args.term
    year = args.term.removeprefix("OT")
    rows = read_inventory(term / "case-list.md", year)
    ws = term / "workspace"
    ws.mkdir(parents=True, exist_ok=True)
    manifest = ws / "manifest.md"
    if manifest.exists() and manifest.stat().st_size and not args.force:
        raise SystemExit(f"{manifest} already exists; term appears opened")

    header = f"# {args.term} Full-Term Event Manifest\n\nGenerated from case-list.md. Open must add validated carryovers from Standing State and any expressly supplied additions before first adjudication.\n\n"
    table = "| Event date | Chunk | Case or matter | Citation or docket | Matter type | Date status or event type | Status |\n|---|---|---|---|---|---|---|\n"
    for date, chunk, case, citation, matter_type, date_status in rows:
        table += f"| {date} | {chunk} | {case} | {citation} | {matter_type} | {date_status} | Open |\n"
    manifest.write_text(header + table, encoding="utf-8")

    (ws / "ledger.md").write_text(
        f"# {args.term} Term Working Ledger\n\nNo current-term Record has yet been committed. Rebuild with tools/rebuild_ledger.py after each Run.\n",
        encoding="utf-8",
    )
    (ws / "continuity.md").write_text(
        f"# {args.term} Term Continuity Note\n\nOpen task must populate this projection from the validated opening state. Records control if this projection conflicts with them.\n",
        encoding="utf-8",
    )
    (ws / "neutral-projection.md").write_text(
        f"# {args.term} Current-Term Neutral Projection\n\nOpen task must populate this sanitized projection from the validated opening state. It must exclude Stone-private material, comparators, provisional commitments, reconciliation, and audit annexes.\n",
        encoding="utf-8",
    )
    print(f"Created workspace for {args.term} with {len(rows)} inventory events")

if __name__ == "__main__":
    main()
