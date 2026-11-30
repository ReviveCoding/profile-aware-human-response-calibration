from __future__ import annotations

import itertools
import math
from dataclasses import dataclass
from typing import Sequence


@dataclass(frozen=True)
class Interval:
    lower: float
    upper: float


def _mass_vertices(lower: Sequence[float], upper: Sequence[float]) -> list[tuple[float, ...]]:
    if len(lower) != len(upper) or not lower:
        raise ValueError("mass bounds must have equal nonzero length")
    if any(a < 0.0 or b > 1.0 or a > b for a, b in zip(lower, upper)):
        raise ValueError("invalid mass bounds")
    vertices: list[tuple[float, ...]] = []
    for free in range(len(lower)):
        for sides in itertools.product((0, 1), repeat=len(lower) - 1):
            mass = [0.0] * len(lower)
            cursor = 0
            for i in range(len(lower)):
                if i == free:
                    continue
                mass[i] = upper[i] if sides[cursor] else lower[i]
                cursor += 1
            mass[free] = 1.0 - math.fsum(mass)
            if lower[free] - 1e-15 <= mass[free] <= upper[free] + 1e-15:
                vertices.append(tuple(max(lower[i], min(upper[i], mass[i])) for i in range(len(lower))))
    if not vertices:
        raise ValueError("mass box does not intersect the simplex")
    return sorted(set(vertices))


def direct_standardized_interval(
    mass_lower: Sequence[float],
    mass_upper: Sequence[float],
    outcome_lower: Sequence[float],
    outcome_upper: Sequence[float],
) -> Interval:
    """Bound a target mean over a box-simplex mass region and profile outcome intervals."""
    if not (len(mass_lower) == len(outcome_lower) == len(outcome_upper)):
        raise ValueError("dimension mismatch")
    vertices = _mass_vertices(mass_lower, mass_upper)
    lower = min(math.fsum(p * y for p, y in zip(mass, outcome_lower)) for mass in vertices)
    upper = max(math.fsum(p * y for p, y in zip(mass, outcome_upper)) for mass in vertices)
    return Interval(lower=lower, upper=upper)
