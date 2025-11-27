from dataclasses import dataclass
from typing import Iterable
import numpy as np


@dataclass
class KalmanFilterState:
    mean: np.ndarray
    cov: np.ndarray

    def copy(self) -> "KalmanFilterState":
        return KalmanFilterState(self.mean.copy(), self.cov.copy())


class KalmanFilter:
    def __init__(self, transition: np.ndarray, process_noise: np.ndarray):
        self.F = transition
        self.Q = process_noise

    def predict(self, state: KalmanFilterState) -> KalmanFilterState:
        mean_pred = self.F @ state.mean
        cov_pred = self.F @ state.cov @ self.F.T + self.Q
        return KalmanFilterState(mean_pred, self._stabilize_cov(cov_pred))

    def update(self, state: KalmanFilterState, H: np.ndarray, R: np.ndarray, y: np.ndarray) -> KalmanFilterState:
        innovation = y - H @ state.mean
        S = H @ state.cov @ H.T + R
        K = state.cov @ H.T @ np.linalg.inv(S)
        mean_upd = state.mean + K @ innovation
        I = np.eye(state.cov.shape[0])
        cov_upd = (I - K @ H) @ state.cov @ (I - K @ H).T + K @ R @ K.T
        return KalmanFilterState(mean_upd, self._stabilize_cov(cov_upd))

    def run(
        self,
        state: KalmanFilterState,
        observations: Iterable[np.ndarray],
        observation_matrices: Iterable[np.ndarray],
        noise_matrices: Iterable[np.ndarray],
    ) -> list[KalmanFilterState]:
        """
        Runs a full predict-update cycle over a sequence of observations.
        Returns the list of posterior states (one per observation).
        """
        history: list[KalmanFilterState] = []
        for y, H, R in zip(observations, observation_matrices, noise_matrices):
            predicted = self.predict(state)
            state = self.update(predicted, H, R, y)
            history.append(state)
        return history

    def log_likelihood(self, state: KalmanFilterState, H: np.ndarray, R: np.ndarray, y: np.ndarray) -> float:
        innovation = y - H @ state.mean
        S = H @ state.cov @ H.T + R
        sign, logdet = np.linalg.slogdet(S)
        if sign <= 0:
            return -np.inf
        dim = len(y)
        mahal = innovation.T @ np.linalg.inv(S) @ innovation
        return -0.5 * (dim * np.log(2 * np.pi) + logdet + mahal)

    def rmse(self, state: KalmanFilterState, truth: np.ndarray) -> float:
        return float(np.sqrt(np.mean((state.mean - truth) ** 2)))

    @staticmethod
    def _stabilize_cov(cov: np.ndarray, eps: float = 1e-9) -> np.ndarray:
        sym = 0.5 * (cov + cov.T)
        min_eig = np.min(np.real(np.linalg.eigvals(sym)))
        if min_eig < eps:
            sym += np.eye(sym.shape[0]) * (eps - min_eig)
        return sym
