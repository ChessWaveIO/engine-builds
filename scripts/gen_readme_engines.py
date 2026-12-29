#!/usr/bin/env python3
"""Regenerate the engine table in README.md from engines/*/engine.yaml and the
release workflow matrix (which decides what is actually built per platform).

    python3 scripts/gen_readme_engines.py
"""
import os, re
import yaml

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PLATFORMS = ["linux-x86_64", "windows-x86_64", "macos-silicon"]
START, END = "<!-- engines:start -->", "<!-- engines:end -->"

wf = yaml.safe_load(open(os.path.join(ROOT, ".github/workflows/release-engines.yml")))
m = wf["jobs"]["build"]["strategy"]["matrix"]
built = {(e, p) for e in m["engine"] for p in m["platform"]}
built -= {(x["engine"], x["platform"]) for x in m.get("exclude", [])}
built |= {(x["engine"], x["platform"]) for x in m.get("include", [])}

rows = []
for eid in sorted({e for e, _ in built}):
    sf = re.match(r"stockfish-(\d+)$", eid)
    y = yaml.safe_load(open(os.path.join(ROOT, "engines", "stockfish" if sf else eid, "engine.yaml")))
    name = f"Stockfish {sf.group(1)}" if sf else y["name"]
    version = ("16.1" if sf.group(1) == "16" else sf.group(1)) if sf else str(y.get("version", ""))
    marks = " | ".join("✓" if (eid, p) in built else "–" for p in PLATFORMS)
    rows.append((name.lower(), f"| {name} | `{eid}` | {version} | {y.get('style', '')} | {y.get('license', '')} | {marks} |"))

table = ["| Engine | Id | Version | Style | License | Linux | Windows | macOS |",
         "| --- | --- | --- | --- | --- | :-: | :-: | :-: |"] + [r for _, r in sorted(rows)]
block = f"{START}\n{len(rows)} engines.\n\n" + "\n".join(table) + f"\n{END}"

path = os.path.join(ROOT, "README.md")
text = open(path).read()
text = re.sub(re.escape(START) + r".*?" + re.escape(END), lambda _: block, text, flags=re.S)
open(path, "w").write(text)
print(f"{len(rows)} engines")
