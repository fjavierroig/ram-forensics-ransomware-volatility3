#!/usr/bin/env python3
"""Verify a memory image hash/size before analysis. Read-only."""
import argparse, hashlib, pathlib, sys
ap = argparse.ArgumentParser(description=__doc__)
ap.add_argument("image"); ap.add_argument("--sha256", help="Expected hash from the register")
a = ap.parse_args()
p = pathlib.Path(a.image)
h = hashlib.sha256()
with p.open("rb") as fh:
    for chunk in iter(lambda: fh.read(8 * 1024 * 1024), b""):
        h.update(chunk)
digest = h.hexdigest()
print(f"file: {p.name}\nsize_gb: {p.stat().st_size / 1e9:.3f}\nsha256: {digest}")
if a.sha256:
    ok = digest.lower() == a.sha256.lower()
    print("hash_match:", ok)
    sys.exit(0 if ok else 1)
