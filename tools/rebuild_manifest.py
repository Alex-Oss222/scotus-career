#!/usr/bin/env python3
"""Rebuild the inventory portion of a term manifest from case-list and Records.

An existing manifest is refreshed in place: only the Status cell of an
inventory row changes, and inventory rows missing from the table are inserted
at their effective date without moving the existing rows. Everything else in
the file, including row order, extra columns and hand-corrected cells, is
preserved. A Stopped, Carry forward, or hand-set Reconciled status persists
until a Record completes the matter or a new flag replaces it. Records that
complete no manifest row are listed, so a date or caption mismatch is not silent.
"""
from __future__ import annotations
import argparse
import re
from pathlib import Path

import case_list

CASE = re.compile(r"^\*\*Case and dockets:\*\*\s*(.+)$", re.M)
EVENT = re.compile(r"^\*\*Event and date:\*\*\s*(.+)$", re.M)
DATE = re.compile(r"\b(\d{4}-\d{2}-\d{2})\b")
DOCKET = re.compile(r"\b(A-\d+|\d{1,3}-\d{1,5}|\d+,?\s*Orig(?:inal)?\b)", re.I)
HEADER = "| Event date | Chunk | Case or matter | Citation or docket | Matter type | Date status or event type | Status |"
# Opened manifests keep these four leading columns but may rename the next two and add columns after Status.
TABLE_PREFIX = "| Event date | Chunk | Case or matter | Citation or docket |"
KEPT = ("Stopped:", "Carry forward:", "Reconciled:", "Open")

def inventory(path: Path, year: str):
    """Manifest seed rows from the case list and whether they need a Date basis column; any problem stops."""
    rows, problems = case_list.read_file(path, year)
    if problems:
        raise SystemExit(f"{path}: {len(rows)} inventory rows read; {len(problems)} problem(s): " + "; ".join(problems[:3]))
    return case_list.manifest_rows(rows, year)

def dockets(text: str):
    return {re.sub(r"[\s,.]+", "", m.group(1)).casefold().replace("original", "orig") for m in DOCKET.finditer(text)}

def caption(text: str):
    # The "+" sim-grant marker and " / " consolidated-caption separator are case-list conventions; case lists
    # may use curly apostrophes where Records use straight ones.
    text = text.casefold().replace("+", " ").replace(" / ", "; ").replace("’", "'").replace("‘", "'")
    return re.sub(r"\s+", " ", text).strip(" ;,.")

def completed(records: Path):
    out = []
    for path in sorted(records.glob("*.md")):
        if path.name.startswith("."):
            continue
        text = path.read_text(encoding="utf-8")
        cm, em = CASE.search(text), EVENT.search(text)
        if not (cm and em):
            continue
        dm = DATE.search(em.group(1))
        if dm:
            out.append((dm.group(1), caption(cm.group(1)), dockets(cm.group(1)), path.name))
    return out

def same_matter(date: str, case: str, citation: str, other_date: str, other_case: str, other_dockets) -> bool:
    """Match on date plus a shared docket, or on the normalized caption."""
    if date != other_date:
        return False
    key = caption(case)
    head = re.split(r"[;,] no\b", other_case)[0]
    return bool(dockets(citation) & other_dockets) or key in other_case or head in key

def status(row, done, stopped, carried, previous: str = ""):
    date, _chunk, case, citation = row[:4]
    key = caption(case)
    if key in stopped:
        return "Stopped: " + stopped[key]
    if key in carried:
        return "Carry forward: " + carried[key]
    found = [name for d, c, dk, name in done if same_matter(date, case, citation, d, c, dk)]
    if found:
        return "Completed: " + ", ".join(found)
    if previous.startswith(KEPT):
        return previous
    return "Open"

def cells(line: str):
    return [c.strip() for c in line.strip().strip("|").split("|")]

# Manifest column names and the seed field each carries when refresh adds a missing row; any other column is left
# blank for the operator. Seed fields: date, chunk, case, citation, matter type, date status or event type, date note.
SEED_FIELD = {
    "event date": 0, "chunk": 1, "case or matter": 2, "citation or docket": 3,
    "matter type": 4, "category": 4, "procedural category": 4,
    "date status or event type": 5, "event type": 5, "review stage": 5,
    "date basis": 6,
}

def refresh(text: str, rows, done, stopped, carried):
    """Return (new text, statuses updated, rows added) for an existing manifest, preserving its line endings."""
    nl = "\r\n" if "\r\n" in text else "\n"
    lines = text.split(nl)
    h = next((i for i, line in enumerate(lines) if line.startswith(TABLE_PREFIX) and "Status" in cells(line)), None)
    if h is None:
        raise SystemExit("existing manifest has no inventory table to refresh")
    header = cells(lines[h])
    width = len(header)
    col = header.index("Status")
    fields = [SEED_FIELD.get(re.sub(r"\s+", " ", name).strip().casefold()) for name in header]
    end = h + 2
    while end < len(lines) and lines[end].startswith("|"):
        end += 1
    existing = [[line, cells(line), False] for line in lines[h + 2:end]]
    added, updated = [], 0
    for index, row in enumerate(rows):
        date, chunk, case, citation, matter_type, date_status, date_note = row
        match = next((e for e in existing if not e[2] and len(e[1]) == width
                      and same_matter(date, case, citation, e[1][0], caption(e[1][2]), dockets(e[1][3]))), None)
        if match:
            match[2] = True
            match.append(index)
            new = status(row, done, stopped, carried, match[1][col])
            if new != match[1][col]:
                match[0] = "| " + " | ".join(match[1][:col] + [new] + match[1][col + 1:]) + " |"
                updated += 1
            continue
        # Place every value by its column name, so a manifest whose middle columns were renamed still lines up.
        values = [row[f] if f is not None else "" for f in fields]
        values[col] = status(row, done, stopped, carried)
        if not all(f in fields for f in (0, 1, 2, 3)):
            raise SystemExit(f"cannot add missing row {case!r}: the manifest table lacks a date, chunk, case or citation column")
        if date_note and 6 not in fields and not (5 in fields and date_status == date_note):
            raise SystemExit(f"cannot add missing row {case!r}: its date note {date_note!r} has no Date basis column "
                             "in the manifest; add the column or the row by hand")
        added.append(((date, index), "| " + " | ".join(values) + " |"))
    orphans = [e[0] for e in existing if not e[2]]
    if orphans:
        raise SystemExit("manifest rows match no case-list entry; reconcile before rebuilding:\n" + "\n".join(orphans))
    # Existing rows keep their order. Each missing row goes after the last row that comes before it by effective
    # date and, on the same date, by case-list order, so the table stays in effective-date and case-list order.
    table = [((e[1][0], e[3]), e[0]) for e in existing]
    for key, line in added:
        at = max((k + 1 for k, (other, _) in enumerate(table) if other <= key), default=0)
        table.insert(at, (key, line))
    lines[h + 2:end] = [line for _, line in table]
    return nl.join(lines), updated, len(added)

def unmatched(text: str, done):
    """Records whose file name the manifest never mentions: they completed no row."""
    return [name for *_, name in done if name not in text]

def parse_kv(values):
    result = {}
    for value in values:
        if "=" not in value:
            raise SystemExit(f"expected CASE=TEXT, got {value!r}")
        key, text = value.split("=", 1)
        result[caption(key)] = text
    return result

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("term", help="OT1993")
    ap.add_argument("--root", type=Path, default=Path(__file__).resolve().parents[1])
    ap.add_argument("--stopped", action="append", default=[], help="CASE=exact blocker")
    ap.add_argument("--carried", action="append", default=[], help="CASE=carry-forward reason")
    args = ap.parse_args()
    root = args.root.resolve()
    term = root / "terms" / args.term
    rows, basis = inventory(term / "case-list.md", args.term.removeprefix("OT"))
    done = completed(term / "records")
    stopped, carried = parse_kv(args.stopped), parse_kv(args.carried)
    unknown = (set(stopped) | set(carried)) - {caption(row[2]) for row in rows}
    if unknown:
        raise SystemExit(f"--stopped/--carried name no case-list entry: {sorted(unknown)}")

    target = term / "workspace" / "manifest.md"
    if target.exists():
        text, updated, added = refresh(target.read_bytes().decode("utf-8"), rows, done, stopped, carried)
        target.write_bytes(text.encode("utf-8"))
        print(f"{target}: {len(rows)} inventory events; {updated} status(es) updated; {added} missing row(s) added")
        for name in unmatched(text, done):
            print(f"  note: Record {name} completes no manifest row; check its date and caption against the case list")
        return
    lines = [
        f"# {args.term} Full-Term Event Manifest", "",
        "Generated from case-list.md and canonical Records. Standing State carryovers or later authorized additions not present in case-list must be appended below the inventory table and preserved on regeneration.",
        "",
        HEADER + (" Date basis |" if basis else ""),
        "|---|---|---|---|---|---|---|" + ("---|" if basis else ""),
    ]
    for row in rows:
        lines.append("| " + " | ".join(list(row[:6]) + [status(row, done, stopped, carried)] + ([row[6]] if basis else [])) + " |")
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text("\n".join(lines) + "\n", encoding="utf-8")
    print(f"{target}: {len(rows)} inventory events")
    for name in unmatched("\n".join(lines), done):
        print(f"  note: Record {name} completes no manifest row; check its date and caption against the case list")

if __name__ == "__main__":
    main()
