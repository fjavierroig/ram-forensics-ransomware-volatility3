#!/usr/bin/env python3
"""Run the fixed Volatility 3 plugin battery on one memory image.

Usage:
    python3 run_volatility_battery.py IMAGE.raw --out outputs/IMAGE_ID [--vol vol.py]

Saves one text file per plugin plus a summary.csv with timings and exit codes.
Analysis only: this script never executes anything from the image.
"""
import argparse, csv, subprocess, sys, time
from pathlib import Path

PLUGINS = [
    "windows.pslist", "windows.psscan", "windows.pstree", "windows.cmdline",
    "windows.netscan", "windows.malware.malfind", "windows.handles",
    "windows.filescan",
]

def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("image", help="Path to the memory image (kept outside this repo)")
    ap.add_argument("--out", required=True, help="Output directory for plugin results")
    ap.add_argument("--vol", default="vol.py", help="Volatility 3 entry point (default: vol.py)")
    args = ap.parse_args()

    out = Path(args.out); out.mkdir(parents=True, exist_ok=True)
    rows = []
    for plugin in PLUGINS:
        start = time.time()
        proc = subprocess.run(
            [sys.executable, args.vol, "-f", args.image, plugin],
            capture_output=True, text=True,
        )
        elapsed = round(time.time() - start, 2)
        (out / f"{plugin}.txt").write_text(proc.stdout + proc.stderr, encoding="utf-8", errors="replace")
        rows.append({"plugin": plugin, "exit_code": proc.returncode, "seconds": elapsed})
        print(f"{plugin}: exit={proc.returncode} {elapsed}s")
    with (out / "summary.csv").open("w", newline="") as fh:
        writer = csv.DictWriter(fh, fieldnames=["plugin", "exit_code", "seconds"])
        writer.writeheader(); writer.writerows(rows)
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
