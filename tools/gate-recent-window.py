#!/usr/bin/env python3
"""Fail until the recency-window measurement note and probe exist."""
import pathlib
import sys

root = pathlib.Path(__file__).resolve().parents[1]
note = root / "docs/RECENT-WINDOW-2026-12-19.md"
probe = root / "tools/recent_window_probe.py"
problems = []
if not note.exists():
    problems.append("docs/RECENT-WINDOW-2026-12-19.md is missing")
else:
    text = note.read_text(encoding="utf-8", errors="replace")
    for needle in ("12", "24", "48", "Recommendation", "Gallery"):
        if needle not in text:
            problems.append(f"note does not contain {needle}")
if not probe.exists():
    problems.append("tools/recent_window_probe.py is missing")
if problems:
    for p in problems:
        print("FAIL:", p)
    sys.exit(1)
print("gate-recent-window: PASS")
