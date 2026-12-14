# Decisions

Questions for the owner. The worker adds entries; the owner answers by editing
the Answer line (from a phone, through the Claude session, is fine). The worker
reads this file at the start of every session.

## D1: CUDA compute for E01, E02, E07

- **Question.** These need a 24 GB CUDA GPU for pi0-FAST. Where should they run?
- **Options.** (a) Rent a 24 GB GPU (L4 or RTX 4090 class) with a monthly cap in
  dollars. (b) Use the owner's always-on Linux machine, if it has an NVIDIA card
  with 24 GB. (c) Skip them this month.
- **Recommendation.** (b) if the card qualifies, else (a) with a cap of about
  $100, which covers roughly 100 GPU-hours at the low end of rental prices.
- **Blocked.** E01, E02, E07.
- **Answer.** _(open)_

## D2: Role of the Linux machine

- **Question.** Should the always-on Linux machine also run work from this repo?
- **Options.** (a) No, the Mac does everything. (b) It runs `cuda` tasks only.
  (c) It runs everything and the Mac is retired from the run.
- **Recommendation.** (b), if it has a suitable NVIDIA card.
- **Answer.** _(open)_

## D3: Release

- **Question.** When and where are results published?
- **Options.** (a) Make this repo public at the end of the month. (b) A separate
  public repo per experiment once its report is done. (c) Decide later.
- **Recommendation.** (b): each report goes out as soon as it is finished.
- **Blocked.** Nothing until a report is finished.
- **Answer.** _(open)_

## D4: Robot sessions

- **Question.** When will the owner be at the arm for `robot` tasks?
- **Recommendation.** Two blocks of half a day each per week, starting with P01.
- **Answer.** _(open)_

## Assumptions in force until answered

- The Mac is an Apple Silicon MacBook with no CUDA; training uses MPS.
- The worker may commit and push to `main`, run local jobs for days, and open
  entries here. It may not spend money or move the arm.
- Tracking is this backlog file, mirrored into Beads if `bd` is installed.
