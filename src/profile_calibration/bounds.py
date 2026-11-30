from __future__ import annotations

import math
from collections.abc import Sequence


def _check(values: Sequence[float], low: float, high: float, alpha: float) -> None:
    if not values:
        raise ValueError("values must be nonempty")
    if not 0.0 < alpha < 1.0:
        raise ValueError("alpha must lie in (0, 1)")
    if low > high:
        raise ValueError("low must not exceed high")
    if any(x < low or x > high for x in values):
        raise ValueError("value outside declared support")


def _radius(values: Sequence[float], low: float, high: float, alpha: float) -> float:
    _check(values, low, high, alpha)
    n = len(values)
    mean = math.fsum(values) / n
    variance = math.fsum((x - mean) ** 2 for x in values) / max(1, n - 1)
    log_term = math.log(3.0 / alpha)
    return math.sqrt(2.0 * variance * log_term / n) + 3.0 * (high - low) * log_term / n


def empirical_bernstein_lower(values: Sequence[float], low: float, high: float, alpha: float) -> float:
    mean = math.fsum(values) / len(values)
    return max(low, mean - _radius(values, low, high, alpha))


def empirical_bernstein_upper(values: Sequence[float], low: float, high: float, alpha: float) -> float:
    mean = math.fsum(values) / len(values)
    return min(high, mean + _radius(values, low, high, alpha))
