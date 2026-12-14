# Results

One folder per run: `results/<experiment>/<run-id>/`, where run-id is
`YYYYMMDD-HHMM-<short-description>`.

## config.json

Everything needed to rerun: git commit, command line, policy, dataset and
environment names, seeds, optimizer and learning rates, steps, batch size,
device.

## metrics.json

```json
{
  "experiment": "E04",
  "run_id": "20261222-0930-global-lr3e-4-seed0",
  "condition": {"setting": "global", "lr": 3e-4, "seed": 0},
  "n_rollouts": 100,
  "success_rate": 0.71,
  "success_ci95": [0.62, 0.79],
  "per_task": {"task_name": {"n": 10, "successes": 7}},
  "wall_clock_hours": 3.4,
  "peak_memory_gb": 11.2,
  "notes": ""
}
```

Add fields as an experiment needs them; never remove these.

## Figures

PNG, under 1 MB each, saved next to the metrics they come from, with the command
that produced them in the experiment's `README.md`.
