import numpy as np

from spatial_interp_kf.covariance import build_process_covariance, squared_exponential_covariance
from spatial_interp_kf.covariance import normalize_covariance


def test_covariance_positive_semidefinite():
    coords = np.array([[0.0, 0.0], [0.1, 0.1], [0.2, 0.2]])
    cov = build_process_covariance(coords, length_scale=0.2, variance=1.0)
    eigvals = np.linalg.eigvalsh(cov)
    assert np.all(eigvals > -1e-6)


def test_covariance_symmetry():
    coords = np.array([[0.0, 0.0], [0.1, 0.2], [0.3, 0.1]])
    cov = squared_exponential_covariance(coords, length_scale=0.5, variance=2.0)
    assert np.allclose(cov, cov.T)


def test_normalize_covariance_has_unit_diag():
    cov = np.array([[4.0, 1.0], [1.0, 9.0]])
    corr = normalize_covariance(cov)
    assert np.allclose(np.diag(corr), np.ones(2))
