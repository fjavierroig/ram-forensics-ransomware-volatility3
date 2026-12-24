# Laboratory and experiment protocol

Status: design phase. Experiments have not started yet.

## 1. Ethics and safety gate (before any real sample)

- [ ] University ethics approval obtained for live samples.
- [ ] Host-only network, no internet route from any guest.
- [ ] No shared folders, no shared clipboard, no drag-and-drop.
- [ ] Clean snapshot per VM, documented configuration (Windows build/patch level, RAM, CPU, disk, network, snapshot ID).
- [ ] Memory images stored only on the external lab disk; never committed, shared or submitted.
- [ ] If anything leaves the lab: stop the VM, revert to snapshot, notify the supervisor.

## 2. Design

- VMs: W10A and W10B (Windows 10), W11 (Windows 11).
- Samples: SIM (own simulator, known key), S1–S5 (five real families, after ethics approval).
- Runs: R1 on W10A, R2 on W10B, R3 on W11 — each sample once per VM.
- Captures per run: BEFORE (baseline after boot and settling), DURING (process active, encryption in progress; record elapsed time and test files modified), AFTER (process exited; record time since exit).
- Total: 54 planned images. Minimum viable scope if delayed: 1 Windows 10 VM, simulator + 3 samples, 1 run, 3 captures = 12 images.
- Capture tools: WinPmem or FTK Imager inside the guest; hypervisor suspension as a cross-check. Record tool, capture duration, image size and SHA-256.

## 3. Naming

`SAMPLE_RUN_VM_POINT_YYYYMMDD-HHMM.raw`, e.g. `SIM_R1_W10A_BEFORE_20270101-1000.raw`.
Image IDs in the register use `SAMPLE_RUN_VM_POINT`.

## 4. Per-run checklist

1. Revert to clean snapshot. 2. Verify isolation. 3. Place identical test-file corpus.
4. Capture BEFORE. 5. Start sample/simulator, note time. 6. Capture DURING at the defined trigger.
7. Wait for exit, capture AFTER. 8. Hash all images (SHA-256). 9. Complete register row and notes/deviations.
10. Revert snapshot. 11. Back up scripts, notes and register (never images to shared locations).

## 5. Analysis

Same Volatility 3 battery, same order, every image:
`pslist, psscan, pstree, cmdline, netscan, malfind, handles, filescan`
(check the current `windows.malware.malfind` plugin path in your Volatility 3 version).
Record per plugin: success/failure, runtime, saved output.

Scoring per artefact: **Recovered** (correctly identified), **Partial** (trace present but incomplete/ambiguous),
**Not recovered**, **Not applicable**, **Not analysed**.

Key recovery is validated first on the simulator, where the key is known, before any real sample.
A negative key-recovery result is a valid result for H3.

## 6. Planned analysis

Recovery percentage per artefact × capture point; consistency across runs; Windows 10 vs Windows 11;
analysis time and plugin failure rate. Disk planning: 54 images × ~4 GB ≈ 216 GB — analyse, compress or delete after recording results.
