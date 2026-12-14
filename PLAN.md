# Plan: four weeks from 2026-12-14

The worker runs on the owner's Apple Silicon MacBook. That machine trains
SmolVLA-sized policies on MPS, runs MuJoCo simulation, and does data and
interpretability work. Anything that needs CUDA or a 24 GB GPU (pi0-FAST,
pi0.5) waits for DECISIONS D1. Anything that moves the real arm waits for the
owner to be present.

## Compute classes

| Class | Meaning | Experiments |
| --- | --- | --- |
| `mac` | Runs here unattended | E03, E04, E08, E10 (sim), E11, E12, FS parts A and B |
| `cuda` | Needs a 24 GB CUDA GPU | E01, E02, E07 |
| `robot` | Needs the real SO-101 and the owner present | E05 (hardware part), E06, E09, E10 (hardware part) |

## Budget

- Unattended compute: the Mac's own GPU, no money spent.
- Per experiment, cap wall-clock at the figure below. If timing (T02) shows a
  plan will not fit, shrink it and record how in `results/<exp>/TIMING.md`.

| Experiment | Wall-clock cap on the Mac |
| --- | --- |
| E10 simulation | 4 days |
| E12 | 2 days |
| E04 | 4 days |
| E03 | 5 days |
| E11 | 4 days |
| E08 | 5 days |
| FS A and B | 4 days |

These overlap: data and analysis tasks run while training jobs run in the
background.

## Weeks

**Week 1 (Dec 14-20): set up and measure.** T00-T05. Projects P08, P11, P25.
Start E10 simulation and the FS census.

**Week 2 (Dec 21-27): simulation and interpretability.** Finish E10 simulation.
E12. E04 at reduced scale.

**Week 3 (Dec 28-Jan 3): optimizers and weight space.** E03 (reduced), E11.

**Week 4 (Jan 4-10): adaptation, fleet study, write-ups.** E08, FS part B,
reports for everything finished, a program summary in `SUMMARY.md`.

**Any week, owner present:** robot tasks in `BACKLOG.md` marked `robot`.

**If D1 is answered with a CUDA budget:** E01, then E02 and E07, on the rented
machine, slotted ahead of week 4's work.

## Weekly checkpoint

Every Sunday, write `logs/WEEK-N.md`: tasks done, results with numbers, gates
passed and failed, hours used against the caps, and the plan for next week.
