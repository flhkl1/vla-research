# Thirty supporting projects

Each ends in code in this repo and a short report with one measured result.
Size is a solo estimate: S up to a week, M two to three weeks, L a month or more.
Class: `mac` (unattended), `robot` (owner present), `mixed` (code here, measurement
on the arm). Projects already in the backlog are marked with their task id.

## VLA deployment

| # | Project | Build and measure | Size | Class |
| --- | --- | --- | --- | --- |
| 1 | Latency budget profiler (P01) | Time every stage from camera exposure to servo write; breakdown for ACT, SmolVLA, pi0.5. | S | robot |
| 2 | Remote policy server benchmark | Pi drives the arm, a GPU serves the policy; inject 0-300 ms delay; success for synchronous, async and real-time chunking. | M | robot |
| 3 | Chunk and horizon auto-tuner | Pick execution horizon and replan interval from measured latency and jitter; compare to defaults on 3 tasks. | M | mixed |
| 4 | Pre-flight check | One command verifying calibration, camera pose, servo temperature and voltage, loop rate. | S | mixed |
| 5 | Camera-shift detection and recovery | Detect a moved camera; success against shift; demonstrations needed to recover. | M | mixed |
| 6 | Site adaptation report | ACT, SmolVLA, pi0.5 on 3 tasks with 50 demonstrations each; cost per point of success. | L | robot |
| 7 | Runtime failure monitor | Flag failures from chunk disagreement or embedding distance; precision, recall, seconds of warning. | M | mixed |
| 8 | Evaluation statistics tool (T04) | Confidence intervals against n; sequential stopping rule. | S | mac |

## Data

| # | Project | Build and measure | Size | Class |
| --- | --- | --- | --- | --- |
| 9 | Cost per usable demonstration-hour | Log collection sessions; scale the model to 10, 100, 1,000 robots. | S | robot |
| 10 | Curation metrics on real demonstrations | Score own teleop data with published metrics, control for episode length, test effect on the policy. | M | mixed |
| 11 | LeRobot dataset linter (P11) | Detect dropped frames, timestamp jitter, idle segments, state-action mismatch; defect rates on public datasets. | S | mac |
| 12 | Diversity against quantity | At 100 demonstrations, vary positions, lighting, operators; in- and out-of-distribution success. | M | robot |
| 13 | Correction flywheel | Deploy, record takeovers, retrain, 5 rounds; success and interventions by round. | L | robot |
| 14 | VLM auto-labeling | VLM labels success and subtask boundaries; agreement with humans. | S | mac |

## Systems infrastructure

| # | Project | Build and measure | Size | Class |
| --- | --- | --- | --- | --- |
| 15 | Telemetry agent | Pi service streaming joint load, temperature, bus errors, loop jitter; overhead. | M | mixed |
| 16 | Run-diff debugger | Align a failed run with the last good one; first divergence; test on 30 seeded faults. | L | mixed |
| 17 | Deployment registry | Checkpoint tied to dataset hash, calibration and camera config; deploy and rollback. | M | mac |
| 18 | Loop jitter on stock OS | Control-loop timing at 30, 50, 100 Hz with and without a real-time kernel. | S | robot |
| 19 | Edge inference | Compile and quantize SmolVLA; success against latency per setting. | M | mixed |
| 20 | Calibrated simulation twin | Identify servo delay and backlash; how well sim success predicts real success. | L | mixed |

## UI and user experience

| # | Project | Build and measure | Size | Class |
| --- | --- | --- | --- | --- |
| 21 | Operator console | Task picker, live cameras, confidence, pause and stop; usability test with 5 new users. | L | mixed |
| 22 | Teleop and collection interface | Episode review, quotas, quality feedback; demonstrations per hour before and after. | M | mixed |
| 23 | Failure review timeline | Video synced with actions and monitor signals; minutes to diagnose with and without. | M | mac |
| 24 | Teach-a-task flow | Guided path to a running policy for a non-engineer; time to first autonomous success. | L | robot |

## Classical robotics and IK

| # | Project | Build and measure | Size | Class |
| --- | --- | --- | --- | --- |
| 25 | IK for the SO-101 (P25) | Analytic, damped least squares, optimization-based; accuracy, speed, singularities, workspace map. | M | mac |
| 26 | Kinematic calibration with a camera | Joint offsets and link errors from AprilTags; error before and after. | M | robot |
| 27 | Planner plus learned grasp against end-to-end | Scripted IK motion with a learned grasp point versus a VLA on 3 tasks. | L | robot |

## Security

| # | Project | Build and measure | Size | Class |
| --- | --- | --- | --- | --- |
| 28 | Instruction guardrail library (from E05a) | Canonicalizer with tunable threshold, allow-list and rejection log. | S | mac |
| 29 | Hardening the robot cell | Threat model and fixes: policy-server auth, network rules, signed checkpoints, audit log. | M | mixed |
| 30 | Safety envelope under the policy | Workspace, velocity and torque limits below the policy, verified against random and worst-case chunks. | M | mixed |
