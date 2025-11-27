Spatial Kalman Interpolation
============================

This repository contains a small yet complete Python package that demonstrates how to fuse Kalman filtering with spatial interpolation on a 2D grid. The code builds a grid-based state, models spatial correlations through a squared exponential kernel, and assimilates irregular observations to reconstruct the underlying field.

Features
--------
- Grid abstraction with handy utilities for reshaping between 2D and 1D representations.
- Covariance builders for spatial priors and observation noise, with correlation normalization helpers.
- Lightweight, fully-documented Kalman filter core (predict/update, log-likelihood, batch runs).
- Spatial interpolator that maps irregular observations onto the grid via bilinear weighting and can process temporal sequences.
- Synthetic data generator to create reproducible demo scenarios.
- CLI entry point to run an end-to-end interpolation demo and visualize results.

Quick start
-----------
1. Create a virtual environment and install dependencies:
   ```
   python -m venv .venv && source .venv/bin/activate
   pip install -e .
   ```
2. Run the demo (saves a PNG):
   ```
   python -m spatial_interp_kf.cli --demo --output demo.png
   ```
3. Explore the package:
   - Core Kalman logic: `spatial_interp_kf/kalman.py`
   - Spatial interpolation: `spatial_interp_kf/interpolator.py`
   - Data generation: `spatial_interp_kf/data_generation.py`
   - Plotting helpers: `spatial_interp_kf/plotting.py`

Project layout
--------------
- `pyproject.toml` — Project metadata and dependencies.
- `spatial_interp_kf/` — Package source code.
- `tests/` — Lightweight tests for covariance construction and filter steps.

Notes on methodology
--------------------
- The state is the field value at each grid cell. Dynamics default to identity with optional smoothing to avoid divergence.
- Observation mapping uses bilinear weights so that off-grid measurements contribute to the four surrounding cells.
- Covariance matrices are dense for clarity; for large grids, switch to sparse representations.

License
-------
MIT
