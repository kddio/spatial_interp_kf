Sample Data
-----------

This directory contains small NumPy arrays produced by the demo pipeline:

- `truth.npy` — Ground-truth field on the grid.
- `obs_points.npy` — Observation coordinates (x, y).
- `obs_values.npy` — Noisy measurements at those coordinates.
- `estimate.npy` — Posterior mean from the Kalman-based spatial interpolator.

Use them for quick plotting or to sanity-check algorithms without re-running the generator.
