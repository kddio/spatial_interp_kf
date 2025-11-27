import numpy as np


class Grid:
    def __init__(self, nx: int, ny: int, xlim=(0.0, 1.0), ylim=(0.0, 1.0)):
        self.nx = nx
        self.ny = ny
        self.xlim = xlim
        self.ylim = ylim
        self.xs = np.linspace(xlim[0], xlim[1], nx)
        self.ys = np.linspace(ylim[0], ylim[1], ny)
        self.xx, self.yy = np.meshgrid(self.xs, self.ys, indexing="ij")

    @property
    def size(self) -> int:
        return self.nx * self.ny

    def flatten(self, arr: np.ndarray) -> np.ndarray:
        return arr.reshape(self.size)

    def reshape(self, vec: np.ndarray) -> np.ndarray:
        return vec.reshape(self.nx, self.ny)

    def coords(self) -> np.ndarray:
        return np.column_stack([self.xx.ravel(), self.yy.ravel()])

    def nearest_indices(self, points: np.ndarray) -> np.ndarray:
        ix = np.clip(np.searchsorted(self.xs, points[:, 0]), 1, self.nx - 1)
        iy = np.clip(np.searchsorted(self.ys, points[:, 1]), 1, self.ny - 1)
        return ix - 1, iy - 1

    def cell_index(self, i: int, j: int) -> int:
        return i * self.ny + j

    def unravel_index(self, idx: int) -> tuple[int, int]:
        i = idx // self.ny
        j = idx % self.ny
        return i, j

    def subgrid(self, step: int = 2) -> "Grid":
        xs = self.xs[::step]
        ys = self.ys[::step]
        sub = Grid(len(xs), len(ys), (xs[0], xs[-1]), (ys[0], ys[-1]))
        return sub

    def pairwise_distances(self) -> np.ndarray:
        coords = self.coords()
        diffs = coords[:, None, :] - coords[None, :, :]
        return np.linalg.norm(diffs, axis=-1)
