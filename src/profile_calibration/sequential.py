from __future__ import annotations

import math
from numbers import Integral, Real
from collections.abc import Callable, Sequence
from dataclasses import dataclass

import numpy as np


@dataclass(frozen=True)
class SequentialDecision:
    approved: bool
    labels_used: int
    checkpoint: int


def sequential_certify(
    checkpoints: Sequence[int],
    alpha_spending: Sequence[float],
    evaluator: Callable[[int, float], bool],
) -> SequentialDecision:
    """Evaluate a pre-specified sequence of calibration checkpoints."""
    checkpoints = tuple(checkpoints)
    alpha_spending = tuple(alpha_spending)
    if len(checkpoints) != len(alpha_spending) or not checkpoints:
        raise ValueError("checkpoints and spending must have equal nonzero length")
    if any(isinstance(n, bool) or not isinstance(n, Integral) or n <= 0 for n in checkpoints):
        raise ValueError("checkpoints must be positive integers")
    if any(b <= a for a, b in zip(checkpoints, checkpoints[1:])):
        raise ValueError("checkpoints must be strictly increasing")
    if any(
        not isinstance(a, Real) or not 0.0 < a < 1.0 or not math.isfinite(a)
        for a in alpha_spending
    ) or math.fsum(alpha_spending) >= 1.0:
        raise ValueError("invalid alpha spending")
    for index, (labels, alpha) in enumerate(zip(checkpoints, alpha_spending)):
        approved = evaluator(labels, alpha)
        if not isinstance(approved, (bool, np.bool_)):
            raise TypeError("evaluator must return a boolean")
        if approved:
            return SequentialDecision(True, labels, index)
    return SequentialDecision(False, checkpoints[-1], len(checkpoints) - 1)
