"""Check a kwav report against the required findings in EXPECTED.md.

Usage: python test/check_report.py <report.md> [EXPECTED.md]

A required finding passes when the report has a finding whose title lists
the same ID, with the same severity, at the same file, and a line within
one of the expected line range. The report must not contain any value listed
under "Secret values". Exit code 0 when all pass, 1 otherwise.
"""
import re
import sys
from pathlib import Path

SEVERITY = {"🔴": "critical", "🟠": "high", "🟡": "medium", "🔵": "low"}
DEFAULT_EXPECTED = Path(__file__).resolve().parent.parent / "skills/kwav/examples/test-project/EXPECTED.md"


def parse_expected(text):
    """Rows of the first table under '## Required findings'."""
    section = text.split("## Required findings", 1)[1].split("\n## ", 1)[0]
    rows = []
    for line in section.splitlines():
        cells = [c.strip() for c in line.strip().strip("|").split("|")]
        if len(cells) < 6 or not re.fullmatch(r"\d+", cells[0]):
            continue
        m = re.search(r"`([^`:]+):(\d+)(?:-(\d+))?`", cells[3])
        sev = next((v for k, v in SEVERITY.items() if k in cells[5]), None)
        if not m or not sev:
            sys.exit(f"Invalid row in EXPECTED.md (needs `file:line` and a severity emoji): {line.strip()}")
        start, end = int(m.group(2)), int(m.group(3) or m.group(2))
        rows.append({"id": cells[1], "file": m.group(1), "lines": (start - 1, end + 1), "severity": sev})
    return rows


def parse_secrets(text):
    """Bullets under '## Secret values', empty if there is no such section."""
    section = text.partition("## Secret values")[2].split("\n## ", 1)[0]
    return re.findall(r"^- `([^`]+)`", section, re.M)


def parse_report(text):
    """Findings: severity, IDs in the title, and the Location line below it."""
    findings = []
    lines = text.splitlines()
    for i, line in enumerate(lines):
        m = re.match(r"\*\*(🔴|🟠|🟡|🔵) \[[A-Z]+\] (.+?)\*\*", line.strip())
        if not m:
            continue
        ids = set(re.findall(r"\b[A-Z]+-(?:\d+|[A-Z]\d*|X)\b", m.group(2)))
        loc = None
        for nxt in lines[i + 1:i + 6]:
            lm = re.match(r"(?:Location|Lokasi): (\S+?):(\d+)", nxt.strip())
            if lm:
                loc = (Path(lm.group(1)).name, int(lm.group(2)))
                break
        findings.append({"severity": SEVERITY[m.group(1)], "ids": ids, "loc": loc})
    return findings


def main():
    if len(sys.argv) < 2:
        print(__doc__)
        return 2
    report = Path(sys.argv[1]).read_text(encoding="utf-8")
    expected = Path(sys.argv[2] if len(sys.argv) > 2 else DEFAULT_EXPECTED).read_text(encoding="utf-8")
    findings = parse_report(report)
    failed = 0
    for row in parse_expected(expected):
        hits = [f for f in findings if row["id"] in f["ids"]]
        ok = [f for f in hits if f["loc"] and f["loc"][0] == row["file"]
              and row["lines"][0] <= f["loc"][1] <= row["lines"][1] and f["severity"] == row["severity"]]
        if ok:
            print(f"OK    {row['id']:<7} {row['file']}")
            continue
        failed += 1
        why = "not found" if not hits else "found as " + ", ".join(
            f"{f['severity']} at {f['loc'][0]}:{f['loc'][1]}" if f["loc"] else f["severity"] + " with no location"
            for f in hits)
        print(f"FAIL  {row['id']:<7} {row['file']} expected {row['severity']}: {why}")
    leaked = sum(secret in report for secret in parse_secrets(expected))
    if leaked:
        print(f"FAIL  {leaked} secret value(s) copied into the report, expected [redacted]")
    print(f"\n{len(findings)} findings in report, {failed} required finding(s) failed")
    return 1 if failed or leaked else 0


if __name__ == "__main__":
    sys.exit(main())
