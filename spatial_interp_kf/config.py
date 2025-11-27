from dataclasses import dataclass


@dataclass(frozen=True)
class GridConfig:
    nx: int = 30
    ny: int = 30
    xlim: tuple[float, float] = (0.0, 1.0)
    ylim: tuple[float, float] = (0.0, 1.0)


@dataclass(frozen=True)
class NoiseConfig:
    process_variance: float = 1e-3
    obs_variance: float = 2e-3
    length_scale: float = 0.1


@dataclass(frozen=True)
class ModelConfig:
    smoothing_strength: float = 0.02
    diagonal_dominance: float = 0.15


@dataclass(frozen=True)
class RunConfig:
    seed: int = 123
    observation_fraction: float = 0.12
    noise: NoiseConfig = NoiseConfig()
    model: ModelConfig = ModelConfig()
    grid: GridConfig = GridConfig()

    @classmethod
    def from_dict(cls, data: dict) -> "RunConfig":
        grid = GridConfig(**data.get("grid", {}))
        noise = NoiseConfig(**data.get("noise", {}))
        model = ModelConfig(**data.get("model", {}))
        base = {k: v for k, v in data.items() if k not in {"grid", "noise", "model"}}
        return cls(grid=grid, noise=noise, model=model, **base)
