#!/usr/bin/env bash
# Fixed Volatility 3 battery for one memory image. Usage: ./run_volatility_battery.sh IMAGE.raw OUTDIR
set -u
IMAGE="${1:?image path required}"; OUT="${2:?output dir required}"
mkdir -p "$OUT"
for plugin in windows.pslist windows.psscan windows.pstree windows.cmdline windows.netscan windows.malware.malfind windows.handles windows.filescan; do
  echo "== $plugin =="
  /usr/bin/time -f "$plugin %e s" vol.py -f "$IMAGE" "$plugin" > "$OUT/$plugin.txt" 2>> "$OUT/timings.log" || echo "$plugin FAILED" >> "$OUT/timings.log"
done
