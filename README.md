# RAM Forensics in Ransomware Incident Response

**What can Volatility 3 recover, and when?**

IS 40 Final Dissertation — Computing, Digital Forensics and Cybersecurity
BSc (Hons) Top Up, Canterbury Christ Church University (2026–2027).

- **Author:** Francisco Javier Roig Minguell (fjavierroig@msmk.university)
- **Supervisor:** Victor Deutsch
- **Status:** experimental design and protocol. Experiments have not started yet; this repository contains no results and no invented findings.

## Research questions

1. Which artefacts relevant to a ransomware incident can be recovered from a Windows memory image with Volatility 3, and how reliably?
2. How does the moment of capture (before, during or after encryption) change what can be recovered?
3. Under what conditions can encryption keys or key material be found in memory?

## Hypotheses

- **H1:** Process, command-line and network artefacts are recovered in most runs while the malware is still running.
- **H2:** Recovery drops clearly after the ransomware process exits, although handles, strings and file-system traces remain.
- **H3:** Key recovery works only for some samples, mainly those keeping the key in process memory until encryption finishes.

## Experimental design at a glance

| Item | Plan |
|---|---|
| Virtual machines | 3 isolated VMs: 2 × Windows 10, 1 × Windows 11, host-only network, no internet, clean snapshots |
| Samples | 5 real ransomware families + 1 self-written simulator with a known key |
| Runs | 3 per sample, one on each VM |
| RAM captures | Before execution, during encryption, after encryption |
| Planned images | 6 × 3 × 3 = **54 memory images** |
| Analysis | Same Volatility 3 plugin battery, same order, on every image |

Plugin battery: `pslist`, `psscan`, `pstree`, `cmdline`, `netscan`, `malfind`, `handles`, `filescan`.

Artefacts scored per image: malicious process and parent, command lines, network connections, injected code, open file handles, mutexes, ransom note and key material — plus analysis time and plugin failures.

## Repository contents

- `docs/protocol.md` — laboratory and experiment protocol, safety and ethics gate, capture definitions and scoring criteria.
- `scripts/run_volatility_battery.py` — runs the fixed plugin battery on one memory image and saves outputs with timings.
- `scripts/run_volatility_battery.sh` — shell wrapper for the same battery.
- `data/experiment_register.csv` — the 54 planned images, pre-filled (no data yet).
- `data/artefact_scoring.csv` — artefact scoring template per image.
- `kali/` — Kali Linux analysis experiments: setup, image verification, Volatility 3 battery runner, scoring and YARA triage.
- `results/` — results tables and charts will go here once experiments are run.
- `poster/` — notes on the A1 dissertation poster that links here by QR code.

## Safety and ethics

Real samples are only handled after university ethics approval, inside an isolated host-only laboratory with no internet, no shared folders and no shared clipboard. **Memory images contain live malware and are never committed, shared or submitted** — see `.gitignore`. Only scripts, protocol, register templates and (later) aggregated results belong in this repository. No personal data and no real victim systems are involved.

## Expected deliverables

Final IS 40 report; results table by sample and capture point; helper scripts; a two-to-three-page response procedure for responders with little Volatility experience; laboratory documentation so another student can rebuild the environment.

## Keywords

Memory forensics · RAM acquisition · Volatility 3 · Ransomware · Incident response · Digital forensics · Malware analysis · Encryption key recovery

## References

Brezinski, D. and Killalea, T. (2002) *Guidelines for Evidence Collection and Archiving*. RFC 3227. IETF.
Case, A. and Richard, G.G. III (2017) Memory forensics: the path forward. *Digital Investigation*, 20, pp. 23–33.
Continella, A. et al. (2016) ShieldFS: a self-healing, ransomware-aware filesystem. *ACSAC '16*, ACM, pp. 336–347.
Kent, K. et al. (2006) *Guide to Integrating Forensic Techniques into Incident Response*. NIST SP 800-86.
Kharraz, A. et al. (2015) Cutting the Gordian knot: a look under the hood of ransomware attacks. *DIMVA 2015*, Springer, pp. 3–24.
Kolodenker, E. et al. (2017) PayBreak: defense against cryptographic ransomware. *ASIA CCS '17*, ACM, pp. 599–611.
Ligh, M.H. et al. (2014) *The Art of Memory Forensics*. Wiley.
