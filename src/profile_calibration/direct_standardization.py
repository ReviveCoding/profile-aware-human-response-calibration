from __future__ import annotations

import itertools
import math
from dataclasses import dataclass
from fractions import Fraction
from typing import Sequence


@dataclass(frozen=True)
class Interval:
    lower: float
    upper: float

    def __post_init__(self) -> None:
        if not (math.isfinite(self.lower) and math.isfinite(self.upper) and self.lower <= self.upper):
            raise ValueError("interval bounds must be finite and ordered")


def _mass_vertices(lower: Sequence[float], upper: Sequence[float]) -> list[tuple[float, ...]]:
    if len(lower) != len(upper) or not lower:
        raise ValueError("mass bounds must have equal nonzero length")
    if any(a < 0.0 or b > 1.0 or a > b for a, b in zip(lower, upper)):
        raise ValueError("invalid mass bounds")
    endpoints = [(a,) if a == b else (a, b) for a, b in zip(lower, upper)]
    vertices: set[tuple[float, ...]] = set()
    for free in range(len(lower)):
        for fixed in itertools.product(*endpoints[:free], *endpoints[free + 1 :]):
            mass = list(fixed)
            mass.insert(free, 1.0 - math.fsum(fixed))
            if lower[free] - 1e-15 <= mass[free] <= upper[free] + 1e-15:
                vertices.add(tuple(max(lower[i], min(upper[i], mass[i])) for i in range(len(lower))))
    if not vertices:
        raise ValueError("mass box does not intersect the simplex")
    return sorted(vertices)


_BOUNDARY_BUDGET = 1_000_000


class NumericalBoundaryError(ValueError):
    """The tolerance-boundary interval could not be resolved within the enumeration budget."""


def _boundary_vertices(
    lower: Sequence[float], upper: Sequence[float], *, above: bool
) -> list[tuple[float, ...]]:
    n = len(lower)
    if n * n > _BOUNDARY_BUDGET:
        raise NumericalBoundaryError("mass tolerance boundary exceeds the work budget")
    base = list(lower if above else upper)
    exact = [Fraction(float(value)) for value in base]
    total = sum(exact, Fraction())
    # With free coordinate i, changing any other endpoint moves the fixed sum
    # toward infeasibility by at least that coordinate's width.
    widths = sorted(
        (Fraction(float(b)) - Fraction(float(a)), i)
        for i, (a, b) in enumerate(zip(lower, upper)) if a < b
    )
    for free in range(n):
        narrowest = next((width for width, i in widths[:2] if i != free), None)
        if narrowest is None:
            continue
        fixed = total - exact[free]
        if above:
            rounded = math.nextafter(float(fixed + narrowest), -math.inf)
            excluded = 1.0 - rounded < lower[free] - 1e-15
        else:
            rounded = math.nextafter(float(fixed - narrowest), math.inf)
            excluded = 1.0 - rounded > upper[free] + 1e-15
        if not excluded:
            # Each varying fixed coordinate contributes two possible endpoints.
            varying = len(widths)
            combinations = (n - varying) * (1 << varying) + varying * (1 << max(0, varying - 1))
            if combinations > _BOUNDARY_BUDGET:
                raise NumericalBoundaryError("mass tolerance boundary exceeds the enumeration budget")
            return _mass_vertices(lower, upper)

    vertices = set()
    for free in range(n):
        mass = 1.0 - math.fsum(base[:free] + base[free + 1 :])
        if lower[free] - 1e-15 <= mass <= upper[free] + 1e-15:
            candidate = base.copy()
            candidate[free] = max(lower[free], min(upper[free], mass))
            vertices.add(tuple(candidate))
    if not vertices:
        raise ValueError("mass box does not intersect the simplex")
    return sorted(vertices)


def _extreme_mean(
    lower: Sequence[float], upper: Sequence[float], outcome: Sequence[float], *, maximize: bool
) -> float:
    # Start at all lower bounds. Every exchange toward a better coefficient can only improve
    # a linear objective, so saturate profiles in objective order until all mass is assigned.
    mass = list(lower)
    remaining = 1.0 - math.fsum(lower)
    for i in sorted(range(len(outcome)), key=outcome.__getitem__, reverse=maximize):
        capacity = upper[i] - lower[i]
        if remaining <= capacity:
            mass[i] = max(lower[i], min(upper[i], 1.0 - math.fsum(mass[:i] + mass[i + 1 :])))
            break
        mass[i] = upper[i]
        remaining -= capacity
    return math.fsum(p * y for p, y in zip(mass, outcome))


def direct_standardized_interval(
    mass_lower: Sequence[float],
    mass_upper: Sequence[float],
    outcome_lower: Sequence[float],
    outcome_upper: Sequence[float],
) -> Interval:
    """Bound a target mean over a box-simplex mass region and profile outcome intervals."""
    if not (len(mass_lower) == len(outcome_lower) == len(outcome_upper)):
        raise ValueError("dimension mismatch")
    if len(mass_lower) != len(mass_upper) or len(mass_lower) == 0:
        raise ValueError("mass bounds must have equal nonzero length")
    if any(a < 0.0 or b > 1.0 or a > b for a, b in zip(mass_lower, mass_upper)):
        raise ValueError("invalid mass bounds")
    if not all(
        math.isfinite(value)
        for bounds in (mass_lower, mass_upper, outcome_lower, outcome_upper)
        for value in bounds
    ):
        raise ValueError("all profile bounds must be finite")
    if any(a > b for a, b in zip(outcome_lower, outcome_upper)):
        raise ValueError("outcome lower bound exceeds upper bound")
    low_sum, high_sum = math.fsum(mass_lower), math.fsum(mass_upper)
    if low_sum <= 1.0 <= high_sum:
        return Interval(
            _extreme_mean(mass_lower, mass_upper, outcome_lower, maximize=False),
            _extreme_mean(mass_lower, mass_upper, outcome_upper, maximize=True),
        )
    if low_sum > 1.0 + 1e-15 or high_sum < 1.0 - 1e-15:
        raise ValueError("mass box does not intersect the simplex")
    vertices = _boundary_vertices(mass_lower, mass_upper, above=low_sum > 1.0)
    lower = min(math.fsum(p * y for p, y in zip(mass, outcome_lower)) for mass in vertices)
    upper = max(math.fsum(p * y for p, y in zip(mass, outcome_upper)) for mass in vertices)
    return Interval(lower=lower, upper=upper)
