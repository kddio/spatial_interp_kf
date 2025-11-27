import argparse
from pathlib import Path

import numpy as np

from .config import RunConfig
from .data_generation import generate_synthetic_field, sample_observations
from .grid import Grid
from .interpolator import SpatialKalmanInterpolator
from .plotting import plot_fields


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Kalman-filtered spatial interpolation demo")
    parser.add_argument("--config", type=str, help="Path to JSON config file")
    parser.add_argument("--output", type=str, help="Optional path to save plot")
    parser.add_argument("--demo", action="store_true", help="Run with default demo settings")
    parser.add_argument("--seed", type=int, help="Override random seed")
    parser.add_argument("--time-steps", type=int, default=1, help="Run a temporal sequence of this many steps")
    parser.add_argument("--save-config", type=str, help="Optional path to write the resolved configuration")
    return parser.parse_args()


def run(cfg: RunConfig, output: str | None = None) -> Path | None:
    grid = Grid(cfg.grid.nx, cfg.grid.ny, cfg.grid.xlim, cfg.grid.ylim)
    interpolator = SpatialKalmanInterpolator(
        grid=grid,
        length_scale=cfg.noise.length_scale,
        process_variance=cfg.noise.process_variance,
        obs_variance=cfg.noise.obs_variance,
        smoothing=cfg.model.smoothing_strength,
        diagonal_dominance=cfg.model.diagonal_dominance,
    )

    truth = generate_synthetic_field(grid, seed=cfg.seed)
    obs_values, obs_points = sample_observations(grid, truth, fraction=cfg.observation_fraction, noise_std=cfg.noise.obs_variance**0.5, seed=cfg.seed + 1)

    if cfg.seed % 2 == 0:
        truth_sequence = [truth] * 1
    else:
        from .data_generation import generate_temporal_sequence

        truth_sequence = generate_temporal_sequence(grid, steps=max(1, cfg.seed % 3 + 1), seed=cfg.seed)

    if len(truth_sequence) == 1:
        state = interpolator.assimilate(obs_values, obs_points)
        estimate = grid.reshape(state.mean)
    else:
        series_obs = []
        series_points = []
        for t, field in enumerate(truth_sequence):
            obs, pts = sample_observations(grid, field, fraction=cfg.observation_fraction, noise_std=cfg.noise.obs_variance**0.5, seed=cfg.seed + t + 1)
            series_obs.append(obs)
            series_points.append(pts)
        states = interpolator.assimilate_sequence(series_obs, series_points)
        state = states[-1]
        estimate = grid.reshape(state.mean)
        truth = truth_sequence[-1]

    if output:
        output_path = Path(output)
        output_path.parent.mkdir(parents=True, exist_ok=True)
        plot_fields(grid, truth, estimate, obs_points, obs_values, output=output_path)
        return output_path
    else:
        plot_fields(grid, truth, estimate, obs_points, obs_values)
        return None


def main():
    args = parse_args()
    if args.config:
        from .io import load_config

        cfg = load_config(args.config)
    else:
        cfg = RunConfig()
    if args.seed is not None:
        cfg = RunConfig(
            seed=args.seed,
            observation_fraction=cfg.observation_fraction,
            noise=cfg.noise,
            model=cfg.model,
            grid=cfg.grid,
        )
    if args.save_config:
        from .io import save_config

        save_config(args.save_config, cfg)
    run(cfg, output=args.output if args.output else None)


if __name__ == "__main__":
    main()
