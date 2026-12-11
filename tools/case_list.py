#!/usr/bin/env python3
"""Read a term's case-list.md inventory for the other tools.

Inventory tables are recognized by their column names, not by column position, so every table
layout the case lists have used reads the same way: the case-index template (No. | Chunk | Caption |
Docket(s) | Event date | Event type | Category | Area of law), its later variants (renamed columns,
a Date basis or Position status column, a note after the date, a full OT_yyyyCHUNKn chunk cell, or
chunks given by "## OT_yyyyCHUNKn" headings instead of a column), and the earlier stable-ID and
exact-chunk forms.

The reader never guesses. Every table in a case list must be a readable inventory table: it needs
caption, event-date, docket-or-citation, and event-type-or-category columns; every column name must
be known; every row must match its header; and every date, chunk, number, stable ID and chunk link
must be valid for the term. Anything else, including an inventory-looking row outside a table, is
reported as a problem with its line number. A new layout is supported by extending this reader
(normally by adding its column names to COLUMNS), never by a per-term adapter or an edit to the case
list. The reader is clerical only: it decides nothing about the matters it lists.

Run directly to print what a case list yields: python tools/case_list.py OT2005
"""
from __future__ import annotations
import argparse
import datetime
import re
from pathlib import Path
from typing import NamedTuple

# Column roles and every header name that has carried each role.
COLUMNS = {
    "no": ("No.", "No", "Sequence", "Seq"),
    "stable_id": ("Stable ID",),
    "chunk": ("Chunk", "Exact chunk", "Exact chunk name", "New chunk", "Suggested chunk"),
    "caption": ("Caption", "Full caption", "Case", "Case name", "Case caption", "Caption / established companions"),
    "citation": ("Citation",),
    "dockets": ("Docket(s)", "Docket or supplied identifier", "Docket(s) or citation", "Docket(s) / Citation",
                "Citation or docket", "Docket and citation", "Docket / citation", "Docket or citation"),
    "date": ("Event date", "Event date and basis"),
    "date_basis": ("Date basis", "Date status"),
    "event_type": ("Event type", "Review stage"),
    "category": ("Category", "Procedural category", "Matter type"),
    "area": ("Area of law",),
    "position": ("Position status",),
}

def _norm(name: str) -> str:
    return re.sub(r"\s+", " ", name).strip().casefold()

ROLE = {_norm(name): role for role, names in COLUMNS.items() for name in names}
HEADING = re.compile(r"^(#{1,6})(?:[ \t]+(.*?))?[ \t]*$")
CHUNK_HEADING = re.compile(r"^OT_(\d{4})CHUNK(\d+)\b")
CHUNK_LABEL = re.compile(r"OT_\d{4}CHUNK\d+")
CHUNK_RANGE = re.compile(r"CHUNK\d+\s*(?:-|–|—|to\b|and\b|&)\s*(?:OT_\d{4}CHUNK)?\d", re.I)
SEPARATOR = re.compile(r"^\|?\s*:?-+:?\s*(?:\|\s*:?-+:?\s*)*\|?\s*$")
CHUNK_CELL = re.compile(r"^(?:OT_(\d{4})CHUNK)?(\d+)$")
CHUNK_LINK = re.compile(r"^\[Chunk\s+(\d+)\]\(([^)]*)\)$")
NUMBER = re.compile(r"^\d+[A-Za-z]?\.?$")
STABLE_ID = re.compile(r"^OT(\d{4})-\d+$")
DATE_CELL = re.compile(r"^(\d{4}-\d{2}-\d{2})(\s.*)?$")
# The first cell of an inventory row: a number (optionally lettered or dotted), a chunk label, or a chunk link.
CANDIDATE = re.compile(r"^\|\s*(?:\d+[A-Za-z]?\.?|OT_\d{4}CHUNK\d+|\[Chunk\s+\d+\]\([^)]*\))\s*\|")

class Row(NamedTuple):
    line: int        # 1-based line in case-list.md
    no: str
    chunk: int
    caption: str
    dockets: str     # citation and docket cells joined by "; " when the table has both
    date: str        # YYYY-MM-DD
    date_note: str   # Date basis or Date status cell, and any note following the date in its cell
    event_type: str
    category: str
    area: str

    def label(self, year: str) -> str:
        return f"OT_{year}CHUNK{self.chunk}"

def _block(line: str):
    """The line without up to three leading spaces, or None when it is indented further or by a tab
    (Markdown then reads it as code, not as a table or heading)."""
    n = len(line) - len(line.lstrip(" "))
    rest = line[n:]
    return rest if n <= 3 and not rest.startswith("\t") else None

def cells(line: str) -> list[str]:
    """Split a Markdown table row into stripped cells; an escaped pipe stays inside its cell, still escaped."""
    s = line.strip()
    if s.startswith("|"):
        s = s[1:]
    if s.endswith("|") and not s.endswith("\\|"):
        s = s[:-1]
    return [c.strip() for c in re.split(r"(?<!\\)\|", s)]

def _date(cell: str):
    m = DATE_CELL.match(cell)
    if not m:
        return None, ""
    try:
        datetime.date.fromisoformat(m.group(1))
    except ValueError:
        return None, ""
    note = (m.group(2) or "").strip()
    if note[:1] in ("—", "–", "-", ":", ";", ","):
        note = note[1:].strip()
    if note.startswith("(") and note.endswith(")") and note.count("(") == 1 and note.count(")") == 1:
        note = note[1:-1].strip()
    return m.group(1), note

def read(text: str, year: str):
    """Return (rows, problems) for a case list. Rows come only from fully readable inventory tables."""
    lines = text.lstrip("﻿").splitlines()
    rows: list[Row] = []
    problems: list[str] = []
    heading = None  # (level, year, chunk) of the governing chunk heading
    i = 0
    while i < len(lines):
        s = _block(lines[i])
        hm = HEADING.match(s) if s is not None else None
        if hm:
            level, title = len(hm.group(1)), (hm.group(2) or "")
            cm = CHUNK_HEADING.match(title)
            if cm:
                heading = (level, cm.group(1), int(cm.group(2)))
                if cm.group(1) != year:
                    problems.append(f"line {i + 1}: chunk heading names {cm.group(1)}, not {year}")
                if len(CHUNK_LABEL.findall(title)) > 1 or CHUNK_RANGE.search(title):
                    problems.append(f"line {i + 1}: chunk heading names more than one chunk")
            elif heading and level <= heading[0]:
                heading = None
            i += 1
            continue
        nxt = _block(lines[i + 1]) if i + 1 < len(lines) else None
        if s is not None and s.startswith("|") and nxt is not None and SEPARATOR.match(nxt):
            header = cells(s)
            end = i + 2
            while end < len(lines) and (b := _block(lines[end])) is not None and b.startswith("|"):
                end += 1
            roles = [ROLE.get(_norm(h)) for h in header]
            unknown = [h for h, r in zip(header, roles) if r is None]
            repeated = sorted({r for r in roles if r and roles.count(r) > 1})
            lacking = [need for need, ok in (
                ("caption", "caption" in roles), ("event date", "date" in roles),
                ("docket or citation", "dockets" in roles or "citation" in roles),
                ("event type or category", "event_type" in roles or "category" in roles)) if not ok]
            if unknown or repeated or lacking:
                why = "; ".join(x for x in (
                    f"unknown column(s) {unknown}" if unknown else "",
                    f"more than one column for {repeated}" if repeated else "",
                    f"no {', '.join(lacking)} column" if lacking else "") if x)
                problems.append(f"line {i + 1}: table is not a readable inventory table ({why}); "
                                f"its {end - i - 2} row(s) are not read")
            else:
                for k in range(i + 2, end):
                    row, problem = _row(_block(lines[k]), k + 1, header, roles, heading, year)
                    if problem:
                        problems.append(problem)
                    else:
                        rows.append(row)
            i = end
            continue
        if CANDIDATE.match(lines[i].strip()):
            problems.append(f"line {i + 1}: inventory-looking row outside a table")
        elif len(re.findall(r"(?<!\\)\|", lines[i])) >= 3:
            problems.append(f"line {i + 1}: table-like line outside a readable table (no header and separator rows)")
        i += 1
    if not rows and not problems:
        problems.append("no inventory table found")
    return rows, problems

def _row(line: str, n: int, header, roles, heading, year: str):
    c = cells(line)
    if len(c) != len(header):
        return None, f"line {n}: {len(c)} cells where the header has {len(header)}"
    if any("\\|" in x for x in c):
        return None, f"line {n}: a cell holds an escaped pipe, which the manifest cannot carry"
    v = dict(zip(roles, c))
    if not v["caption"]:
        return None, f"line {n}: empty caption"
    if "no" in v and not NUMBER.match(v["no"]):
        return None, f"line {n}: No. cell {v['no']!r} is not a number"
    if "stable_id" in v:
        sm = STABLE_ID.match(v["stable_id"])
        if not sm or sm.group(1) != year:
            return None, f"line {n}: stable ID {v['stable_id']!r} is not OT{year}-n"
    date, note = _date(v["date"])
    if not date:
        return None, f"line {n}: event date {v['date']!r} does not begin with a valid YYYY-MM-DD date"
    if "chunk" in v:
        cm, lm = CHUNK_CELL.match(v["chunk"]), CHUNK_LINK.match(v["chunk"])
        if cm:
            if cm.group(1) and cm.group(1) != year:
                return None, f"line {n}: chunk label names {cm.group(1)}, not {year}"
            chunk = int(cm.group(2))
        elif lm:
            chunk = int(lm.group(1))
            target = re.search(r"OT_(\d{4})CHUNK(\d+)", lm.group(2))
            if target and (target.group(1) != year or int(target.group(2)) != chunk):
                return None, f"line {n}: chunk link names chunk {chunk} but points to OT_{target.group(1)}CHUNK{target.group(2)}"
        else:
            return None, f"line {n}: chunk cell {v['chunk']!r} is not a chunk number or OT_{year}CHUNKn label"
        if chunk < 1:
            return None, f"line {n}: chunk {chunk} is not a chunk number"
        if heading and heading[2] != chunk:
            return None, f"line {n}: chunk cell {chunk} disagrees with its OT_{heading[1]}CHUNK{heading[2]} heading"
    elif heading:
        if heading[1] != year:
            return None, f"line {n}: chunk heading names {heading[1]}, not {year}"
        chunk = heading[2]
    else:
        return None, f"line {n}: no chunk column and no OT_{year}CHUNKn heading above the table"
    if "citation" in v and "dockets" in v:
        dockets = "; ".join(x for x in (v["citation"], v["dockets"]) if x)
    else:
        dockets = v.get("citation", v.get("dockets", ""))
    notes = [x for x in (v.get("date_basis", ""), note) if x]
    return Row(n, v.get("no", ""), chunk, v["caption"], dockets, date, "; ".join(notes),
               v.get("event_type", ""), v.get("category", ""), v.get("area", "")), None

def read_file(path: Path, year: str):
    return read(path.read_text(encoding="utf-8-sig"), year)

def manifest_rows(rows, year: str):
    """Manifest seed rows in effective-date order, ties kept in case-list order:
    (date, chunk label, case, citation or docket, matter type, date status or event type, date note).
    The second value is True when the manifest needs a Date basis column, because the event-type cell
    does not already carry the date note."""
    ordered = sorted(rows, key=lambda r: r.date)
    seeds = [(r.date, r.label(year), r.caption, r.dockets, r.category, r.event_type or r.date_note, r.date_note)
             for r in ordered]
    return seeds, any(r.event_type and r.date_note for r in ordered)

def main():
    ap = argparse.ArgumentParser(description="Print what a term's case list yields, or its problems.")
    ap.add_argument("term", help="e.g. OT2005")
    ap.add_argument("--root", type=Path, default=Path(__file__).resolve().parents[1])
    args = ap.parse_args()
    year = args.term.removeprefix("OT")
    rows, problems = read_file(args.root.resolve() / "terms" / args.term / "case-list.md", year)
    counts = {}
    for r in rows:
        counts[r.chunk] = counts.get(r.chunk, 0) + 1
    print(f"{args.term}: {len(rows)} inventory rows; chunks " + ", ".join(f"{k}: {counts[k]}" for k in sorted(counts)))
    for p in problems:
        print(" - problem:", p)
    raise SystemExit(1 if problems else 0)

if __name__ == "__main__":
    main()
