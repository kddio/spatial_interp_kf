import json
from pathlib import Path

from .config import RunConfig


def load_config(path: str | Path) -> RunConfig:
    data = json.loads(Path(path).read_text())
    return RunConfig.from_dict(data)


def save_array(path: str | Path, arr) -> None:
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("wb") as f:
        import numpy as np

        np.save(f, arr)


def save_config(path: str | Path, cfg: RunConfig) -> None:
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8") as f:
        data = {
            "seed": cfg.seed,
            "observation_fraction": cfg.observation_fraction,
            "noise": cfg.noise.__dict__,
            "model": cfg.model.__dict__,
            "grid": {
                "nx": cfg.grid.nx,
                "ny": cfg.grid.ny,
                "xlim": list(cfg.grid.xlim),
                "ylim": list(cfg.grid.ylim),
            },
        }
        json.dump(data, f, indent=2)
