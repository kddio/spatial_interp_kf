import matplotlib.pyplot as plt
import numpy as np


def plot_fields(grid, truth, estimate, obs_points=None, obs_values=None, title="Spatial Kalman Interpolation", output=None):
    fig, axes = plt.subplots(1, 2, figsize=(10, 4.5), constrained_layout=True)
    vmin = min(np.min(truth), np.min(estimate))
    vmax = max(np.max(truth), np.max(estimate))

    im0 = axes[0].imshow(truth.T, origin="lower", extent=(grid.xlim[0], grid.xlim[1], grid.ylim[0], grid.ylim[1]), vmin=vmin, vmax=vmax, cmap="viridis")
    axes[0].set_title("Ground truth")
    axes[0].set_xlabel("x")
    axes[0].set_ylabel("y")
    fig.colorbar(im0, ax=axes[0], fraction=0.046)

    im1 = axes[1].imshow(estimate.T, origin="lower", extent=(grid.xlim[0], grid.xlim[1], grid.ylim[0], grid.ylim[1]), vmin=vmin, vmax=vmax, cmap="viridis")
    axes[1].set_title("KF estimate")
    axes[1].set_xlabel("x")
    axes[1].set_ylabel("y")
    fig.colorbar(im1, ax=axes[1], fraction=0.046)

    if obs_points is not None and obs_values is not None:
        axes[1].scatter(obs_points[:, 0], obs_points[:, 1], c=obs_values, cmap="viridis", edgecolor="white", s=40, linewidths=0.6)

    fig.suptitle(title)
    if output:
        fig.savefig(output, dpi=200)
    return fig, axes


def plot_residuals(grid, truth, estimate, output=None):
    fig, ax = plt.subplots(figsize=(5, 4), constrained_layout=True)
    resid = (estimate - truth).T
    im = ax.imshow(resid, origin="lower", extent=(grid.xlim[0], grid.xlim[1], grid.ylim[0], grid.ylim[1]), cmap="coolwarm")
    ax.set_title("Residuals (estimate - truth)")
    ax.set_xlabel("x")
    ax.set_ylabel("y")
    fig.colorbar(im, ax=ax, fraction=0.046)
    if output:
        fig.savefig(output, dpi=200)
    return fig, ax
