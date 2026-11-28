#!/usr/bin/env python3
"""Create the four-file term workspace scaffold from the case-list inventory."""
from __future__ import annotations
import argparse
from pathlib import Path

import case_list

def read_inventory(path: Path, year: str):
    """Manifest seed rows from the case list; any problem reading it stops the Open before anything is written."""
    rows, problems = case_list.read_file(path, year)
    if problems:
        raise SystemExit(f"{path}: {len(rows)} inventory rows read; {len(problems)} problem(s): " + "; ".join(problems[:3]))
    return case_list.manifest_rows(rows, year)

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("term", help="OT1993")
    ap.add_argument("--root", type=Path, default=Path(__file__).resolve().parents[1])
    ap.add_argument("--force", action="store_true")
    args = ap.parse_args()
    root = args.root.resolve()
    term = root / "terms" / args.term
    year = args.term.removeprefix("OT")
    rows, basis = read_inventory(term / "case-list.md", year)
    ws = term / "workspace"
    ws.mkdir(parents=True, exist_ok=True)
    manifest = ws / "manifest.md"
    if manifest.exists() and manifest.stat().st_size and not args.force:
        raise SystemExit(f"{manifest} already exists; term appears opened")

    header = f"# {args.term} Full-Term Event Manifest\n\nGenerated from case-list.md. Open must add validated carryovers from Standing State and any expressly supplied additions before first adjudication, in their own table below this inventory table so that tools/rebuild_manifest.py can still refresh it.\n\n"
    table = "| Event date | Chunk | Case or matter | Citation or docket | Matter type | Date status or event type | Status |"
    table += " Date basis |\n|---|---|---|---|---|---|---|---|\n" if basis else "\n|---|---|---|---|---|---|---|\n"
    for row in rows:
        table += "| " + " | ".join(list(row[:6]) + ["Open"] + ([row[6]] if basis else [])) + " |\n"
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
