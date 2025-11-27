import numpy as np

from spatial_interp_kf.config import RunConfig
from spatial_interp_kf.grid import Grid
from spatial_interp_kf.interpolator import SpatialKalmanInterpolator


def test_variance_map_shape():
    cfg = RunConfig()
    grid = Grid(cfg.grid.nx, cfg.grid.ny, cfg.grid.xlim, cfg.grid.ylim)
    interpolator = SpatialKalmanInterpolator(
        grid=grid,
        length_scale=cfg.noise.length_scale,
        process_variance=cfg.noise.process_variance,
        obs_variance=cfg.noise.obs_variance,
        smoothing=cfg.model.smoothing_strength,
        diagonal_dominance=cfg.model.diagonal_dominance,
    )
    state = interpolator.assimilate(np.array([0.0, 0.1]), np.array([[0.1, 0.1], [0.2, 0.2]]))
    var_map = interpolator.variance_map(state)
    assert var_map.shape == (cfg.grid.nx, cfg.grid.ny)
