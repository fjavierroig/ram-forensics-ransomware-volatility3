# Experiments in Kali Linux (analysis side)

Kali is the **analysis** machine. Ransomware samples/simulator run only inside the
isolated Windows VMs (host-only, no internet, after ethics approval) — never in
Kali and never on the host. Memory images are copied to Kali on the lab disk,
hashed, and analysed read-only. Images are never committed to this repository.

## Workflow per image

1. Copy image from the lab disk; verify SHA-256 against the experiment register.
2. `python3 verify_image.py IMAGE.raw --sha256 <hash-from-register>`
3. `python3 run_experiment_analysis.py IMAGE.raw --image-id SIM_R1_W10A_DURING --out outputs/`
   Runs the fixed Volatility 3 battery in order, saves one file per plugin,
   timings, exit codes, and a strings extract for ransom-note/mutex/key searches.
4. Score artefacts in `../data/artefact_scoring.csv`
   (Recovered / Partial / Not recovered / Not applicable).
5. `python3 score_results.py ../data/artefact_scoring.csv`
   Prints recovery % per artefact x capture point with the n behind each figure.

## Setup

`bash setup_kali.sh` installs Volatility 3 into a Python venv (`~/vol3-venv`),
plus yara and strings tooling, and prints versions to record in the register.
Record exact versions (Kali, Python, Volatility 3, plugin paths) for reproducibility;
check the current `windows.malware.malfind` plugin name in your build.

## Experiments you can run now (no samples needed)

- **E0 Toolchain test:** analyse a clean Windows baseline image; confirm all 8
  plugins run, record runtimes and any failures.
- **E1 Simulator validation:** once the simulator exists, confirm the known key
  and process/cmdline artefacts are found in DURING and lost/kept in AFTER.
- **E2 Repeatability:** same image analysed twice must give identical scoring.
- **E3 Timing:** analysis minutes per image/plugin for the response procedure.

Real-sample experiments (S1-S5) start only after the ethics/safety gate in
`../docs/protocol.md` is complete.
