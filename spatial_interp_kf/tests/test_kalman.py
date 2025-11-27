import numpy as np

from spatial_interp_kf.kalman import KalmanFilter, KalmanFilterState


def test_predict_and_update_shapes():
    F = np.eye(2)
    Q = np.eye(2) * 0.1
    kf = KalmanFilter(F, Q)
    state = KalmanFilterState(mean=np.zeros(2), cov=np.eye(2))
    predicted = kf.predict(state)
    H = np.eye(2)
    R = np.eye(2) * 0.05
    obs = np.array([1.0, -1.0])
    updated = kf.update(predicted, H, R, obs)
    assert updated.mean.shape == (2,)
    assert updated.cov.shape == (2, 2)


def test_filter_moves_toward_observation():
    F = np.eye(1)
    Q = np.array([[0.0]])
    kf = KalmanFilter(F, Q)
    state = KalmanFilterState(mean=np.array([0.0]), cov=np.array([[1.0]]))
    predicted = kf.predict(state)
    H = np.eye(1)
    R = np.array([[0.01]])
    obs = np.array([2.0])
    updated = kf.update(predicted, H, R, obs)
    assert updated.mean[0] > 0.5


def test_log_likelihood_finite():
    F = np.eye(1)
    Q = np.array([[0.0]])
    kf = KalmanFilter(F, Q)
    state = KalmanFilterState(mean=np.array([0.0]), cov=np.array([[0.5]]))
    H = np.eye(1)
    R = np.array([[0.1]])
    obs = np.array([0.1])
    ll = kf.log_likelihood(state, H, R, obs)
    assert np.isfinite(ll)
