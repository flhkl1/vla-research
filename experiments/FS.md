# FS: Fleet study, one policy, many sites

Topics: systems engineering for deploying many robots in many places, and data
quality. Part A and B: `mac`. Part C: `robot` and owner interviews.

## Question

When the same arm and policy are deployed at many sites, which differences
between sites and which data defects cost the most success, and how does bring-up
effort scale with the number of sites?

## Part A: census (depends P11)

- Treat each public SO-100 or SO-101 LeRobot dataset on the Hugging Face Hub as a
  site. Find them with `huggingface_hub` by the LeRobot tag, and keep those whose
  `meta/info.json` names an SO-100 or SO-101 robot type.
- Download metadata first; download video or data only for the datasets needed by
  P11's checks, into `data/`, never into git.
- Per dataset: camera count and names, frame rate, episode count and length,
  joint ranges, task strings, and P11 defect rates (dropped frames, timestamp
  jitter, idle segments, state-action mismatch).
- Output: `experiments/FS/census.csv` (metadata only, no raw data) and summary
  figures.

## Part B: held-out sites (depends FSa, T02)

- Pick one task family (pick and place) from the census.
- Train SmolVLA on 1, 4, 16, 64 sites (as many as exist and fit the budget) and
  measure action error on held-out sites. Repeat with P11-flagged episodes
  removed.
- Closed-loop evaluation on the owner's rig is part of Part C.

## Part C: operations (robot, owner)

A bring-up log on the owner's rig and every new cell configuration (hours by
activity, failures by cause, time to first success), plus 10 structured
interviews with deployment engineers using the same failure taxonomy. The cost
model from project 9 is fitted to 10, 100 and 1,000 sites.

## Gate

At least 40 usable datasets in one task family after linting. Below that, widen
the family before training.

## Prediction

Held-out error falls roughly with the log of the number of training sites, and
camera placement explains more of the remaining error than lighting or objects.
Filtering defects helps most at small site counts.

## Output

The census table, held-out error against number of sites with and without
filtering, and the failure taxonomy. The report states that Hub data is
hobbyist data and keeps measured numbers separate from extrapolation.

## Worker notes
