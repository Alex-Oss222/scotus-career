#!/usr/bin/env python3
"""Deterministic repository checks.

These checks are clerical only. They do not predict votes, choose holdings,
decide precedent meaning, form coalitions, apply Marks, or decide whether a
historical departure is substantively justified.
"""
from __future__ import annotations
import argparse
import os
import re
import subprocess
import sys
from pathlib import Path

import case_list

CHUNK = re.compile(r"OT_(\d{4})CHUNK(\d+)\.md$")
RECORD_NAME = re.compile(r".+_[A-Za-z0-9_-]+_\d{4}-\d{2}-\d{2}\.md$", re.I)
RECORD_LABELS = (
    "**Case and dockets:**",
    "**Event and date:**",
    "**Result:**",
    "**Version / lineage:**",
)
PUBLIC_HEADINGS = (
    "Event", "Participation", "Public Action", "Judgment & Remedy",
    "Opinion Topology", "Holdings", "Precedent Treatment",
    "Law After Decision", "Separate Writings", "Procedure After Action",
    "Source Notes",
)
FORBIDDEN_PUBLIC = [
    re.compile(r"\buser-directed\b", re.I),
    re.compile(r"\bversion\s+\d", re.I),
    re.compile(r"\bcommit\s+[0-9a-f]{7,40}\b", re.I),
    re.compile(r"\bresearch cutoff\b", re.I),
    re.compile(r"\bthe simulated\s+[A-Z][A-Za-z'’.-]*\s+holding\b"),
    re.compile(r"^##\s+Simulation Workflow Blockers\s*$", re.M | re.I),
]
# Placeholder sentences tools/open_term.py writes into a new workspace.
OPEN_STUB = "Open task must populate this"
LEDGER_STUB = "No current-term Record has yet been committed"

def term_closed(term: Path) -> bool:
    """A term is closed once its Commit pass has written the Term-Close Dossier."""
    return (term / "close" / "TERM_CLOSE_DOSSIER.md").exists()

def chunks(path: Path):
    return {int(m.group(2)): p for p in path.glob("OT_*CHUNK*.md") if (m := CHUNK.match(p.name))}

SHA_TOKEN = re.compile(r"(?<![0-9A-Za-z_])([0-9a-f]{7,40})(?![0-9A-Za-z_])")
COMMIT_WORD = re.compile(r"\bcommit\s+$", re.I)

def commit_refs(text: str) -> set[str]:
    """Lowercase hex tokens that look like commit references: a standalone token (no adjacent letter,
    digit or underscore, so file names such as lower_90f3d963.txt are skipped) mixing letters and
    digits, or any standalone hex token written directly after the word "commit"."""
    refs = set()
    for m in SHA_TOKEN.finditer(text):
        sha = m.group(1)
        mixed = any(c.isdigit() for c in sha) and any(c.isalpha() for c in sha)
        if mixed or COMMIT_WORD.search(text[max(0, m.start() - 12):m.start()]):
            refs.add(sha)
    return refs

def git_object_exists(root: Path, sha: str) -> bool:
    return subprocess.run(["git", "-C", str(root), "cat-file", "-e", sha + "^{commit}"],
                          stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL).returncode == 0

def missing_commits(root: Path, shas: list[str]) -> set[str]:
    """The references that do not resolve to a commit, asked of one git process; falls back to one call each."""
    if not shas:
        return set()
    p = subprocess.run(["git", "-C", str(root), "cat-file", "--batch-check"], capture_output=True, text=True,
                       input="".join(f"{s}^{{commit}}\n" for s in shas))
    lines = p.stdout.splitlines()
    if p.returncode or len(lines) != len(shas):
        return {s for s in shas if not git_object_exists(root, s)}
    return {s for s, line in zip(shas, lines) if line.split()[1:2] != ["commit"]}

def markdown_files(base: Path):
    """Markdown files under base, in path order, never entering a folder named stone."""
    found = []
    for folder, dirs, files in os.walk(base):
        dirs[:] = sorted(d for d in dirs if d.lower() != "stone")
        found += [Path(folder) / f for f in sorted(files) if f.endswith(".md")]
    return found

def projection(text: str):
    marker = "## Public Projection"
    i = text.find(marker)
    return text[i + len(marker):].strip() if i >= 0 else None

def check_render_input(root: Path, term: Path, path: Path, errors: list[str]):
    text = path.read_text(encoding="utf-8")
    blocks = list(re.finditer(r"<!-- source-record: ([^>]+) -->\n(.*?)(?=\n---\n|\Z)", text, re.S))
    if not blocks:
        errors.append(f"{path.relative_to(root)}: no generated source-record blocks")
        return
    for m in blocks:
        name, body = m.group(1).strip(), m.group(2).strip()
        record = term / "records" / name
        if not record.exists():
            errors.append(f"{path.relative_to(root)}: missing source Record {name}")
            continue
        expected = projection(record.read_text(encoding="utf-8"))
        if expected is None:
            errors.append(f"{record.relative_to(root)}: missing Public Projection")
        elif body != expected:
            errors.append(f"{path.relative_to(root)}: projection drift from {name}")

def completed_by_chunk(manifest_text: str):
    """Map each chunk label to the Records its manifest rows mark Completed."""
    lines = manifest_text.splitlines()
    h = next((i for i, line in enumerate(lines) if line.startswith("| Event date | Chunk | Case or matter |")), None)
    out: dict[str, set[str]] = {}
    if h is None:
        return out
    cols = [c.strip() for c in lines[h].strip().strip("|").split("|")]
    ci, si = cols.index("Chunk"), cols.index("Status")
    # A matter still open can carry Records for completed component actions (e.g. separate emergency applications
    # within one bundle); those Records belong to the chunk's Render Input too.
    ki = cols.index("Completed component Records") if "Completed component Records" in cols else None
    for line in lines[h + 2:]:
        if not line.startswith("|"):
            break
        cells = [c.strip() for c in line.strip().strip("|").split("|")]
        if len(cells) != len(cols):
            continue
        if cells[si].startswith("Completed:"):
            out.setdefault(cells[ci], set()).update(x.strip() for x in cells[si][len("Completed:"):].split(","))
        if ki is not None and cells[ki]:
            out.setdefault(cells[ci], set()).update(re.findall(r"[\w.()-]+\.md", cells[ki]))
    return out

def render_input_coverage(rel: str, text: str, expected: set[str]):
    """Errors when a Render Input drops, duplicates or adds events relative to the manifest."""
    errors = []
    names = [x.strip() for x in re.findall(r"<!-- source-record: ([^>]+) -->", text)]
    dupes = sorted({x for x in names if names.count(x) > 1})
    if dupes:
        errors.append(f"{rel}: duplicate source-record blocks: {dupes}")
    m = re.search(r"\*\*Completed events:\*\*\s*(\d+)", text)
    if m and int(m.group(1)) != len(names):
        errors.append(f"{rel}: header says {m.group(1)} completed events but carries {len(names)} blocks")
    missing, extra = sorted(expected - set(names)), sorted(set(names) - expected)
    if missing:
        errors.append(f"{rel}: omits Records the manifest marks Completed for this chunk: {missing[:5]}")
    if extra:
        errors.append(f"{rel}: carries Records the manifest does not mark Completed for this chunk: {extra[:5]}")
    return errors

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("term", help="e.g. OT1993")
    ap.add_argument("--root", type=Path, default=Path(__file__).resolve().parents[1])
    args = ap.parse_args()
    root = args.root.resolve()
    term = root / "terms" / args.term
    errors, warnings = [], []
    examined: list[str] = []  # what this run actually looked at, printed so a pass shows its scope
    if not term.exists():
        raise SystemExit(f"missing term folder: {term}")

    modern = int(args.term.removeprefix("OT")) >= 1993

    # Global Holdings volume synchronization.
    if modern:
        p = subprocess.run([sys.executable, str(root / "tools" / "holdings_volumes.py"), "check", "--root", str(root)],
                           capture_output=True, text=True)
        if p.returncode:
            errors.append("Holdings doctrinal volumes are stale or unsynchronized: " + (p.stderr.strip() or p.stdout.strip()))
        examined.append("Holdings volumes")

    briefs = chunks(term / "briefs") if (term / "briefs").exists() else {}
    rin = chunks(term / "render-inputs") if (term / "render-inputs").exists() else {}
    out = chunks(term / "output") if (term / "output").exists() else {}

    for n in sorted(out):
        if n not in rin:
            errors.append(f"chunk {n}: output exists without Render Input")
    for n in sorted(rin):
        if n not in briefs:
            errors.append(f"chunk {n}: Render Input exists without matching brief")
        check_render_input(root, term, rin[n], errors)

    # Runtime split freshness is required once a chunk has a Render Input or output.
    if modern:
        for n in sorted(set(rin) | set(out)):
            brief = briefs.get(n)
            if not brief:
                continue
            p = subprocess.run([sys.executable, str(root / "tools" / "split_chunk.py"), str(brief), "--check"],
                               capture_output=True, text=True)
            if p.returncode:
                errors.append(f"chunk {n}: stale runtime split: " + (p.stderr.strip() or p.stdout.strip()))
        # A brief for a chunk not yet run must still split cleanly, so a layout the splitter cannot
        # read is caught when the brief is supplied, not after the chunk has been adjudicated.
        for n in sorted(set(briefs) - set(rin) - set(out)):
            p = subprocess.run([sys.executable, str(root / "tools" / "split_chunk.py"), str(briefs[n]), "--parse-only"],
                               capture_output=True, text=True)
            if p.returncode:
                errors.append(f"chunk {n}: brief does not split: " + (p.stderr.strip() or p.stdout.strip()).splitlines()[-1])
        examined.append(f"{len(briefs)} briefs split-checked")

    # The case list must be read in full before inventory coverage means anything. A problem reading it is an
    # error for an open term and a warning for a closed one (Term-Close Dossier written).
    case_path = term / "case-list.md"
    closed = term_closed(term)
    parsed: list[str] = []
    if modern and case_path.exists():
        inventory, problems = case_list.read_file(case_path, args.term.removeprefix("OT"))
        parsed = [r.caption for r in inventory]
        examined.append(f"{len(parsed)} case-list rows")
        if problems:
            (warnings if closed else errors).append(
                f"case-list.md: {len(parsed)} inventory rows read, {len(problems)} problem(s); inventory coverage "
                f"unverified; first: {problems[0][:160]}")
    elif modern and (term / "workspace" / "manifest.md").exists():
        (warnings if closed else errors).append("case-list.md missing; inventory coverage unverified")

    # Four-file workspace and manifest coverage after Open.
    ws = term / "workspace"
    manifest = ws / "manifest.md"
    if modern and manifest.exists():
        required = ["manifest.md", "ledger.md", "continuity.md", "neutral-projection.md"]
        for name in required:
            if not (ws / name).exists():
                errors.append(f"workspace missing {name}")
        # open_term's placeholder sentences must be replaced by the Open; once Records exist they are an error.
        has_records = (term / "records").exists() and any(p for p in (term / "records").glob("*.md") if not p.name.startswith("."))
        stubbed = [name for name, stub in (("continuity.md", OPEN_STUB), ("neutral-projection.md", OPEN_STUB),
                                           ("ledger.md", LEDGER_STUB if has_records else None))
                   if stub and (ws / name).exists() and stub in (ws / name).read_text(encoding="utf-8")]
        if stubbed:
            (errors if has_records or closed else warnings).append(
                f"workspace still holds open_term's placeholder text in {stubbed}"
                + ("" if has_records or closed else "; the Open is not finished"))
        listed = set(parsed)
        mtext = manifest.read_text(encoding="utf-8")
        # The "+" sim-grant marker and " / " or "; " companion separators are case-list conventions.
        flat = lambda s: re.sub(r"\s+", " ", s.replace("+", " ").replace(" / ", "; ")).strip(" ;")
        mflat = flat(mtext)
        missing = sorted(case for case in listed if flat(case) not in mflat)
        if missing:
            errors.append(f"manifest omits {len(missing)} case-list matters; first: {missing[:5]}")
        examined.append(f"manifest coverage of {len(listed)} distinct case-list captions")
        # Each chunk's Render Input carries exactly the events its manifest rows mark Completed.
        done = completed_by_chunk(mtext)
        for n in sorted(rin):
            errors += render_input_coverage(str(rin[n].relative_to(root)), rin[n].read_text(encoding="utf-8"),
                                            done.get(f"OT_{args.term.removeprefix('OT')}CHUNK{n}", set()))

    examined.append(f"{len(rin)} Render Inputs")

    # Record naming and fixed interface.
    records = [p for p in sorted((term / "records").glob("*.md")) if not p.name.startswith(".")] \
        if (term / "records").exists() else []
    examined.append(f"{len(records)} Records")
    for p in records:
        text = p.read_text(encoding="utf-8")
        if modern and not RECORD_NAME.match(p.name):
            errors.append(f"nonstandard new Record filename: {p.name}")
        if modern:
            first = "\n".join(text.splitlines()[:12])
            for label in RECORD_LABELS:
                if label not in first:
                    errors.append(f"{p.relative_to(root)}: missing opening label {label}")
            proj = projection(text)
            if proj is None:
                errors.append(f"{p.relative_to(root)}: missing Public Projection")
            else:
                positions = []
                for heading in PUBLIC_HEADINGS:
                    m = re.search(rf"^##\s+(?:\d+\.\s*)?{re.escape(heading)}\s*$", proj, re.M | re.I)
                    if not m:
                        errors.append(f"{p.relative_to(root)}: Public Projection missing {heading}")
                    else:
                        positions.append(m.start())
                if positions and positions != sorted(positions):
                    errors.append(f"{p.relative_to(root)}: Public Projection blocks out of order")

    # Public voice checks.
    if (term / "output").exists():
        examined.append(f"{len(list((term / 'output').glob('*.md')))} outputs")
        for p in sorted((term / "output").glob("*.md")):
            text = p.read_text(encoding="utf-8")
            for rx in FORBIDDEN_PUBLIC:
                if rx.search(text):
                    errors.append(f"{p.relative_to(root)}: public workflow/provenance leak matching {rx.pattern}")

    standing = root / "state" / "STANDING_STATE.md"
    if standing.exists() and "blob/main/state/STANDING_STATE.md#" in standing.read_text(encoding="utf-8"):
        errors.append("state/STANDING_STATE.md contains a self-referential publication link")

    # Commit references in internal history (close/ and records/) must resolve.
    history = [(p, sorted(commit_refs(p.read_text(encoding="utf-8"))))
               for sub in ("close", "records") for p in markdown_files(term / sub)]
    missing = missing_commits(root, sorted({sha for _, shas in history for sha in shas}))
    for p, shas in history:
        for sha in shas:
            if sha in missing:
                warnings.append(f"{p.relative_to(root)}: referenced commit not found: {sha}")
    examined.append(f"{len(history)} close and Record files for commit references")

    # Candidates should not survive a committed close.
    if closed:
        candidates = sorted((term / "close").glob("*.candidate.md"))
        if candidates:
            errors.append("committed close still contains candidate files: " + ", ".join(p.name for p in candidates))

    print("Examined: " + "; ".join(examined))
    if errors:
        print("ERRORS")
        for x in errors:
            print(" -", x)
    if warnings:
        print("WARNINGS")
        for x in warnings:
            print(" -", x)
    if errors:
        raise SystemExit(1)
    print(f"OK: {args.term}; {len(warnings)} warning(s)")

if __name__ == "__main__":
    main()
