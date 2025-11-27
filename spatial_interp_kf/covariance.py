import numpy as np


def squared_exponential_covariance(coords: np.ndarray, length_scale: float, variance: float) -> np.ndarray:
    diffs = coords[:, None, :] - coords[None, :, :]
    dist2 = np.sum(diffs**2, axis=-1)
    return variance * np.exp(-0.5 * dist2 / (length_scale**2 + 1e-12))


def build_process_covariance(coords: np.ndarray, length_scale: float, variance: float, jitter: float = 1e-6) -> np.ndarray:
    base = squared_exponential_covariance(coords, length_scale, variance)
    return base + jitter * np.eye(base.shape[0])


def observation_noise(num_obs: int, variance: float) -> np.ndarray:
    return np.eye(num_obs) * variance


def normalize_covariance(cov: np.ndarray) -> np.ndarray:
    std = np.sqrt(np.clip(np.diag(cov), 1e-12, None))
    outer = np.outer(std, std)
    with np.errstate(divide="ignore", invalid="ignore"):
        corr = cov / outer
    corr[np.isnan(corr)] = 0.0
    return corr
