import numpy as np

from .grid import Grid


def generate_synthetic_field(grid: Grid, seed: int = 0) -> np.ndarray:
    rng = np.random.default_rng(seed)
    xc, yc = 0.35, 0.55
    sigma = 0.1
    base = np.exp(-((grid.xx - xc) ** 2 + (grid.yy - yc) ** 2) / (2 * sigma**2))
    ripple = 0.2 * np.sin(6 * grid.xx) * np.cos(5 * grid.yy)
    noise = 0.05 * rng.standard_normal(grid.xx.shape)
    field = base + ripple + noise
    return field


def sample_observations(grid: Grid, field: np.ndarray, fraction: float, noise_std: float, seed: int) -> tuple[np.ndarray, np.ndarray]:
    rng = np.random.default_rng(seed)
    num_cells = grid.size
    num_obs = max(3, int(num_cells * fraction))
    flat_idx = rng.choice(num_cells, size=num_obs, replace=False)
    obs_points = grid.coords()[flat_idx]
    true_values = field.reshape(grid.size)[flat_idx]
    observations = true_values + rng.normal(0.0, noise_std, size=num_obs)
    return observations, obs_points


def advect_field(field: np.ndarray, dx: float, dy: float) -> np.ndarray:
    shifted = np.roll(field, shift=int(dx), axis=0)
    shifted = np.roll(shifted, shift=int(dy), axis=1)
    return shifted


def generate_temporal_sequence(grid: Grid, steps: int, seed: int = 0) -> list[np.ndarray]:
    fields = []
    base = generate_synthetic_field(grid, seed=seed)
    for t in range(steps):
        jitter = 0.01 * np.sin(0.5 * t) * grid.xx + 0.01 * np.cos(0.4 * t) * grid.yy
        advected = advect_field(base, dx=t % 2, dy=(t // 2) % 2)
        fields.append(advected + jitter)
    return fields
