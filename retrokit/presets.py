from dataclasses import dataclass
from typing import Final


@dataclass(frozen=True, slots=True, kw_only=True)
class RetroPreset:
    name: str
    texel_density: float
    min_resolution: int
    max_resolution: int


STANDARD_RETRO: Final[RetroPreset] = RetroPreset(
    name="Standard Retro",
    texel_density=64.0,
    min_resolution=32,
    max_resolution=512,
)
