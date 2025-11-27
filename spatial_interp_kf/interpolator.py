import numpy as np

from .covariance import build_process_covariance, observation_noise
from .grid import Grid
from .kalman import KalmanFilter, KalmanFilterState


class SpatialKalmanInterpolator:
    def __init__(self, grid: Grid, length_scale: float, process_variance: float, obs_variance: float, smoothing: float, diagonal_dominance: float):
        self.grid = grid
        coords = grid.coords()
        self.Q = build_process_covariance(coords, length_scale=length_scale, variance=process_variance)
        self.obs_variance = obs_variance
        self.F = self._build_transition_matrix(smoothing, diagonal_dominance)
        self.kf = KalmanFilter(transition=self.F, process_noise=self.Q)

    def _build_transition_matrix(self, smoothing: float, diagonal_dominance: float) -> np.ndarray:
        n = self.grid.size
        F = np.eye(n) * (1 + diagonal_dominance)
        for i in range(self.grid.nx):
            for j in range(self.grid.ny):
                idx = i * self.grid.ny + j
                neighbors = []
                if i > 0:
                    neighbors.append(((i - 1) * self.grid.ny + j))
                if i < self.grid.nx - 1:
                    neighbors.append(((i + 1) * self.grid.ny + j))
                if j > 0:
                    neighbors.append((i * self.grid.ny + j - 1))
                if j < self.grid.ny - 1:
                    neighbors.append((i * self.grid.ny + j + 1))
                for nidx in neighbors:
                    F[idx, nidx] += smoothing / max(len(neighbors), 1)
        return F

    def _observation_matrix(self, points: np.ndarray) -> np.ndarray:
        ix, iy = self.grid.nearest_indices(points)
        H = np.zeros((len(points), self.grid.size))
        for k, (i, j) in enumerate(zip(ix, iy)):
            x0, x1 = self.grid.xs[i], self.grid.xs[i + 1]
            y0, y1 = self.grid.ys[j], self.grid.ys[j + 1]
            tx = (points[k, 0] - x0) / max(x1 - x0, 1e-12)
            ty = (points[k, 1] - y0) / max(y1 - y0, 1e-12)
            weights = {
                (i, j): (1 - tx) * (1 - ty),
                (i + 1, j): tx * (1 - ty),
                (i, j + 1): (1 - tx) * ty,
                (i + 1, j + 1): tx * ty,
            }
            for (ii, jj), w in weights.items():
                idx = ii * self.grid.ny + jj
                H[k, idx] = w
        return H

    def assimilate(self, observations: np.ndarray, obs_points: np.ndarray, prior: KalmanFilterState | None = None) -> KalmanFilterState:
        if prior is None:
            mean0 = np.zeros(self.grid.size)
            cov0 = np.eye(self.grid.size) * self.obs_variance
            prior = KalmanFilterState(mean0, cov0)

        predicted = self.kf.predict(prior)
        H = self._observation_matrix(obs_points)
        R = observation_noise(len(observations), self.obs_variance)
        return self.kf.update(predicted, H, R, observations)

    def assimilate_sequence(
        self,
        observation_series: list[np.ndarray],
        point_series: list[np.ndarray],
        prior: KalmanFilterState | None = None,
    ) -> list[KalmanFilterState]:
        if prior is None:
            mean0 = np.zeros(self.grid.size)
            cov0 = np.eye(self.grid.size) * self.obs_variance
            prior = KalmanFilterState(mean0, cov0)
        H_list = [self._observation_matrix(p) for p in point_series]
        R_list = [observation_noise(len(y), self.obs_variance) for y in observation_series]
        return self.kf.run(prior, observation_series, H_list, R_list)

    def variance_map(self, state: KalmanFilterState) -> np.ndarray:
        diag = np.clip(np.diag(state.cov), 0.0, None)
        return self.grid.reshape(diag)

    def normalized_residuals(self, state: KalmanFilterState, observations: np.ndarray, obs_points: np.ndarray) -> np.ndarray:
        H = self._observation_matrix(obs_points)
        R = observation_noise(len(observations), self.obs_variance)
        innovation = observations - H @ state.mean
        S = np.diag(H @ state.cov @ H.T) + np.diag(R)
        return innovation / np.sqrt(S + 1e-9)
