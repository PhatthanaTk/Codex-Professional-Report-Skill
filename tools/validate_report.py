#!/usr/bin/env python3
"""Simple Markdown report quality checker."""
from __future__ import annotations

import re
import sys
from pathlib import Path

REQUIRED_HINTS = [
    "Executive Summary",
    "Goal",
    "Scope",
    "Assumption",
    "Requirement",
    "Recommendation",
    "Implementation",
    "Risk",
    "Checklist",
]


def check_report(path: Path) -> int:
    text = path.read_text(encoding="utf-8")
    missing = [hint for hint in REQUIRED_HINTS if re.search(hint, text, re.I) is None]
    headings = re.findall(r"^#{1,4}\s+", text, flags=re.M)
    tables = re.findall(r"^\|.+\|$", text, flags=re.M)

    print(f"Report: {path}")
    print(f"Headings: {len(headings)}")
    print(f"Table rows: {len(tables)}")

    if missing:
        print("Missing quality hints:")
        for item in missing:
            print(f"- {item}")
        return 1

    print("Quality gate: PASS")
    return 0


if __name__ == "__main__":
    if len(sys.argv) != 2:
        print("Usage: python tools/validate_report.py <report.md>")
        raise SystemExit(2)
    raise SystemExit(check_report(Path(sys.argv[1])))
