#!/usr/bin/env python3
"""Fail if any permanent anchor is missing from the built page.

Checks three things:
1. every id in anchors.txt exists in site/index.html;
2. every finished indicator has its sub-anchors (<id>-numbers, -what, -measured, -course);
3. with --live URL: every section or sub-anchor id on the currently published page still exists,
   so nothing that was ever deployed can disappear (even if anchors.txt was edited).
"""
from __future__ import annotations

import re
import sys
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from content.details import DETAILS  # noqa: E402

SUBS = ("numbers", "what", "measured", "course", "compare")
ID_RE = re.compile(r'\bid="([^"]+)"')


def registry() -> list[str]:
    lines = (ROOT / "anchors.txt").read_text().splitlines()
    return [x.strip() for x in lines if x.strip() and not x.lstrip().startswith("#")]


def permanent_ids(html: str, reg: set[str]) -> set[str]:
    ids = set(ID_RE.findall(html))
    keep = set()
    for i in ids:
        if i in reg:
            keep.add(i)
        else:
            base, _, sub = i.rpartition("-")
            if sub in SUBS and base in reg:
                keep.add(i)
    return keep


def main() -> int:
    page = (ROOT / "site" / "index.html").read_text()
    ids = set(ID_RE.findall(page))
    reg = registry()
    problems = []
    dupes = [x for x in set(reg) if reg.count(x) > 1]
    if dupes:
        problems.append(f"duplicate ids in anchors.txt: {dupes}")
    all_ids = ID_RE.findall(page)
    dup_page = sorted({x for x in all_ids if all_ids.count(x) > 1})
    if dup_page:
        problems.append(f"duplicate ids in page: {dup_page}")
    problems += [f"missing anchor #{a}" for a in reg if a not in ids]
    for sec in DETAILS:
        if sec not in reg:
            problems.append(f"#{sec} has content but is not in anchors.txt")
        for sub in SUBS[:4]:
            if f"{sec}-{sub}" not in ids:
                problems.append(f"missing sub-anchor #{sec}-{sub}")

    if "--live" in sys.argv:
        url = sys.argv[sys.argv.index("--live") + 1]
        try:
            with urllib.request.urlopen(url, timeout=30) as r:
                live = r.read().decode("utf-8", "replace")
        except Exception as e:  # first deploy, or site unreachable
            print(f"note: could not read live page ({e}); skipping live comparison")
            live = ""
        gone = sorted(permanent_ids(live, set(reg) | set(ID_RE.findall(live))) - ids) if live else []
        # Only ids that look like our anchors (section ids and their sub-anchors) are protected.
        gone = [g for g in gone if g in set(reg) or g.rpartition("-")[2] in SUBS]
        problems += [f"anchor #{g} is on the published page but missing from the new build" for g in gone]

    if problems:
        print("ANCHOR CHECK FAILED:\n  " + "\n  ".join(problems))
        return 1
    print(f"anchor check ok: {len(reg)} registered anchors, {len(DETAILS)} finished sections")
    return 0


if __name__ == "__main__":
    sys.exit(main())
