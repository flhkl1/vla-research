# vla-research

A month-long research program on deploying vision-language-action (VLA) policies:
twelve experiments, one fleet study and thirty supporting projects, run by a
Claude Code worker on an Apple Silicon MacBook and steered from a phone, around
a single SO-101 arm.

This repo is the single source of truth. The plan, the instructions for every
experiment, the task backlog, the daily log and the results all live here, so a
person or an agent can clone it and know what to do next.

## Layout

| Path | Contents |
| --- | --- |
| `AGENTS.md` | Operating rules for anyone (human or agent) doing work in this repo. Read first. `CLAUDE.md` imports it. |
| `scripts/check_env.py` | Prints the machine facts that `HARDWARE.md` needs. |
| `PLAN.md` | The four-week schedule and what is in or out of unattended scope. |
| `BACKLOG.md` | Every task with an id, dependencies and a done-condition. |
| `experiments/` | One design doc per experiment (E01-E12) plus the fleet study. |
| `projects/README.md` | The thirty supporting projects. |
| `logs/` | One dated entry per working day. `logs/TEMPLATE.md` is the format. |
| `results/` | `results/<experiment>/<run-id>/` with `config.json`, `metrics.json`, figures. |
| `DECISIONS.md` | Questions waiting on the owner, and the answers once given. |
| `HARDWARE.md` | Inventory of the machine doing the work. Filled in by task T00. |

## Experiments

| Id | Title | Topic | Unattended? |
| --- | --- | --- | --- |
| E01 | Train a VLA's retriever on the VLA's own loss | In-context learning for VLAs | Needs CUDA (DECISIONS D1) |
| E02 | Move one task into the weights | In-context learning for VLAs | Needs CUDA (DECISIONS D1) |
| E03 | Muon against AdamW for VLA fine-tuning | Optimizers | Yes |
| E04 | One learning rate for three networks | Optimizers | Yes |
| E05 | Near-benign prompt attacks on the SO-101 | Security | Simulation part only |
| E06 | Text in the scene: end-to-end VLA against a VLM planner | Security | No (real arm) |
| E07 | What a retrieved demonstration costs in control rate | In-context learning | Needs CUDA (DECISIONS D1) |
| E08 | Adapt by weights or by context | Meta-learning | Yes |
| E09 | Minutes of robot time from 60% to 95% | RL | No (real arm) |
| E10 | Action space and control rate | Environments, IK | Simulation part only |
| E11 | Merging per-site adapters | Weight space | Yes |
| E12 | Does a VLA compute forward kinematics? | Interpretability | Yes |
| FS | Fleet study: one policy, many sites | Systems, data quality | Parts A and B |

## How the month runs

1. The worker clones this repo and reads `AGENTS.md`.
2. It takes the first task in `BACKLOG.md` whose dependencies are done.
3. It does the task, writes results under `results/`, appends to today's log,
   marks the task done, commits and pushes.
4. Anything that needs the owner goes in `DECISIONS.md`; the worker moves to the
   next unblocked task instead of waiting.

Predictions in the experiment docs are hypotheses written before any run.
GPU-hour figures are untimed estimates; T02 replaces them with measurements.
