# Backlog

Take the first `todo` task whose dependencies are all `done`. Classes: `mac` runs
here unattended, `cuda` waits for DECISIONS D1, `robot` waits for the owner.
Statuses: `todo`, `doing`, `blocked` (say why in the log), `done`.

## Setup

| Id | Task | Class | Depends | Done when | Status |
| --- | --- | --- | --- | --- | --- |
| T00 | Set up the Python environment (Python 3.11 or 3.12, `uv` or conda), install `lerobot[smolvla]`, `mujoco`, `stable-baselines3`, `scikit-learn`, `matplotlib`, `pandas`. Run `python scripts/check_env.py` and fill `HARDWARE.md`. | mac | none | `HARDWARE.md` filled; `check_env.py` shows torch with MPS available | todo |
| T01 | If `bd` (Beads) is installed, read `bd --help`, run `bd init` in this repo, and create one issue per row of this file with its dependencies. If not installed, note it in the log and mark done. | mac | T00 | `bd ready` lists the same next task as this file, or the log says Beads is absent | todo |
| T02 | Time the Mac. SmolVLA: 500 fine-tuning steps at batch 8 and 32 on MPS, peak memory, and inference latency per action chunk. ACT: same. Write `results/TIMING.md` with steps per hour and projected hours for each experiment in `PLAN.md`. | mac | T00 | `results/TIMING.md` has measured numbers and a fits / does-not-fit line per experiment | todo |
| T03 | Check simulation. Try LIBERO through LeRobot with offscreen rendering; if it fails, try LeRobot's MetaWorld environment. Run 10 rollouts of a public SmolVLA checkpoint for the environment that works. Record the choice in DECISIONS as D5 (answered by you). | mac | T00 | One environment renders and returns success flags; choice recorded | todo |
| T04 | Shared evaluation harness in `src/vla_research/eval.py`: run N rollouts over a task list with fixed seeds, write `metrics.json`, compute task-level bootstrap CIs, and a sequential stopping rule (project P08). Unit tests in `tests/`. | mac | T03 | `pytest` passes; harness reproduces T03's numbers | todo |

## Projects needed by the experiments

| Id | Task | Class | Depends | Done when | Status |
| --- | --- | --- | --- | --- | --- |
| P11 | LeRobot dataset linter (see `projects/README.md`, project 11). | mac | T00 | Runs on 5 public datasets; report in `projects/p11/REPORT.md` | todo |
| P25 | IK for the SO-101: analytic (if derivable), damped least squares, and optimization-based; accuracy, speed, singularity behavior, workspace map (project 25). | mac | T00 | Gate of E10 met in simulation (10 cm square within 3 mm) | todo |

## Experiments the Mac can run

| Id | Task | Class | Depends | Done when | Status |
| --- | --- | --- | --- | --- | --- |
| E10a | Action space and control rate, simulation part (`experiments/E10.md`). | mac | P25, T04 | Both heatmaps and the checklist written | todo |
| FSa | Fleet study part A, dataset census (`experiments/FS.md`). | mac | P11 | Census table committed; gate checked | todo |
| E12 | Does a VLA compute forward kinematics? (`experiments/E12.md`). | mac | E10a | Probe and steering figures; report | todo |
| E04 | One learning rate for three networks (`experiments/E04.md`). | mac | T02, T04 | Update-ratio traces and success curves; report | todo |
| E03 | Muon against AdamW (`experiments/E03.md`). | mac | E04 | Success-against-rate curves; report | todo |
| E11 | Merging per-site adapters (`experiments/E11.md`). | mac | E04 | Site-by-policy matrix and barrier heatmap; report | todo |
| E05a | Prompt attacks, simulation part (`experiments/E05.md`). | mac | E04 | Attack and defense table in simulation; canonicalizer library (project 28) | todo |
| E08 | Adapt by weights or by context (`experiments/E08.md`). | mac | E03 | Success-against-k plot; report | todo |
| FSb | Fleet study part B, held-out sites (`experiments/FS.md`). | mac | FSa, T02 | Error-against-sites plot; report | todo |
| R01 | Program summary `SUMMARY.md`: one paragraph and one figure per finished experiment, list of blocked items and why. | mac | all `mac` rows | `SUMMARY.md` committed | todo |

## Needs CUDA (blocked until D1)

| Id | Task | Class | Depends | Done when | Status |
| --- | --- | --- | --- | --- | --- |
| E01 | Retriever trained on the VLA's own loss (`experiments/E01.md`). | cuda | T04, D1 | Report | blocked |
| E02 | Move one task into the weights (`experiments/E02.md`). | cuda | E01 | Report | blocked |
| E07 | What a retrieved demonstration costs in control rate (`experiments/E07.md`). | cuda | E01 | Report | blocked |

## Needs the robot and the owner

| Id | Task | Class | Depends | Done when | Status |
| --- | --- | --- | --- | --- | --- |
| P01 | Latency budget profiler on the real arm (project 1). Code can be written and dry-run beforehand. | robot | T00 | Breakdown table for ACT and SmolVLA | todo |
| E05b | Prompt attacks on the SO-101 (`experiments/E05.md`). | robot | E05a | Hardware table | todo |
| E06 | Text in the scene (`experiments/E06.md`). | robot | P01 | Three-outcome chart | todo |
| E09 | HIL-SERL on a peg task (`experiments/E09.md`). | robot | P01 | Success and intervention curves | todo |
| E10b | Action space and control rate, hardware part. | robot | E10a | Sim-to-real rank comparison | todo |
| FSc | Fleet study part C, bring-up log and interviews. | robot | FSa | Failure taxonomy with hours | todo |
