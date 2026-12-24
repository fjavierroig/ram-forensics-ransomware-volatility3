#!/usr/bin/env python3
"""Analyse one memory image in Kali: fixed Volatility 3 battery + strings.

Analysis only. Never executes anything from the image or any sample.
Usage: python3 run_experiment_analysis.py IMAGE.raw --image-id SIM_R1_W10A_DURING --out outputs/
"""
import argparse, csv, hashlib, pathlib, subprocess, sys, time

PLUGINS = ["windows.pslist", "windows.psscan", "windows.pstree", "windows.cmdline",
           "windows.netscan", "windows.malware.malfind", "windows.handles", "windows.filescan"]
KEYWORDS = ["ransom", "decrypt", "bitcoin", "mutex", ".onion", "your files", "encrypted"]

def sha256(path):
    h = hashlib.sha256()
    with open(path, "rb") as fh:
        for chunk in iter(lambda: fh.read(8 * 1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()

def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("image"); ap.add_argument("--image-id", required=True)
    ap.add_argument("--out", default="outputs"); ap.add_argument("--vol", default="vol")
    a = ap.parse_args()
    out = pathlib.Path(a.out) / a.image_id; out.mkdir(parents=True, exist_ok=True)
    print(f"{a.image_id} sha256={sha256(a.image)}")
    rows = []
    for plugin in PLUGINS:
        t = time.time()
        proc = subprocess.run([a.vol, "-f", a.image, plugin], capture_output=True, text=True)
        secs = round(time.time() - t, 2)
        (out / f"{plugin}.txt").write_text(proc.stdout + proc.stderr, encoding="utf-8", errors="replace")
        rows.append({"image_id": a.image_id, "plugin": plugin, "exit_code": proc.returncode, "seconds": secs})
        print(plugin, "exit", proc.returncode, f"{secs}s")
    # Strings extract filtered to ransomware-relevant keywords (both encodings)
    hits = []
    for enc in ("-a", "-a -el"):
        proc = subprocess.run(f"strings {enc} {a.image!r}", shell=True, capture_output=True, text=True)
        hits += [ln for ln in proc.stdout.splitlines() if any(k in ln.lower() for k in KEYWORDS)]
    (out / "strings_keywords.txt").write_text("\n".join(sorted(set(hits))), encoding="utf-8")
    with (out / "summary.csv").open("w", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=["image_id", "plugin", "exit_code", "seconds"])
        w.writeheader(); w.writerows(rows)
    print(f"Done: {out} (score artefacts in data/artefact_scoring.csv)")
    return 0

if __name__ == "__main__":
    sys.exit(main())
