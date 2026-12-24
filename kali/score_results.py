#!/usr/bin/env python3
"""Recovery % per artefact x capture point from data/artefact_scoring.csv.

Recovered = 1, Partial = 0.5. Not applicable / Not analysed are excluded,
and the n behind every percentage is printed. No data -> no percentages.
"""
import csv, sys, collections, pathlib
path = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else "../data/artefact_scoring.csv")
artefacts = ["process","parent_process","cmdline","network","injected_code_malfind","handles","mutex","ransom_note","key_material"]
score = {"Recovered": 1.0, "Partial": 0.5, "Not recovered": 0.0}
agg = collections.defaultdict(lambda: [0.0, 0])
for row in csv.DictReader(path.open()):
    point = row["image_id"].rsplit("_", 1)[-1]
    for art in artefacts:
        v = (row.get(art) or "").strip()
        if v in score:
            agg[(art, point)][0] += score[v]; agg[(art, point)][1] += 1
if not agg:
    print("No scored images yet: experiments have not started, so no percentages.")
    raise SystemExit(0)
for art in artefacts:
    cells = []
    for point in ("BEFORE", "DURING", "AFTER"):
        total, n = agg.get((art, point), [0.0, 0])
        cells.append(f"{point}: {100*total/n:.0f}% (n={n})" if n else f"{point}: - (n=0)")
    print(f"{art:24s} " + " | ".join(cells))
