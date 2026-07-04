#!/usr/bin/env python3
"""Regenerate data/SOURCES.md from data/facilities.json."""
import json
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
d = json.loads((ROOT/"data/facilities.json").read_text())
lines = ["# Sources\n", f"*Auto-generated from `data/facilities.json` (v{d['meta']['version']}, as of {d['meta']['as_of']}). Regenerate with `python3 scripts/make_sources_md.py`.*\n"]
for s in sorted(d["sources"], key=lambda x: x["id"]):
    lines.append(f"- **`{s['id']}`** — [{s['title']}]({s['url']}) ({s['date']})")
(ROOT/"data/SOURCES.md").write_text("\n".join(lines)+"\n")
print(f"wrote data/SOURCES.md with {len(d['sources'])} sources")
