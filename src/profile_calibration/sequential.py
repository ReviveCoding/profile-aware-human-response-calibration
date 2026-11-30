from __future__ import annotations

from collections.abc import Callable, Sequence
from dataclasses import dataclass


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
    if len(checkpoints) != len(alpha_spending) or not checkpoints:
        raise ValueError("checkpoints and spending must have equal nonzero length")
    if any(b <= a for a, b in zip(checkpoints, checkpoints[1:])):
        raise ValueError("checkpoints must be strictly increasing")
    if any(a <= 0.0 for a in alpha_spending) or sum(alpha_spending) >= 1.0:
        raise ValueError("invalid alpha spending")
    for index, (labels, alpha) in enumerate(zip(checkpoints, alpha_spending)):
        if evaluator(labels, alpha):
            return SequentialDecision(True, labels, index)
    return SequentialDecision(False, checkpoints[-1], len(checkpoints) - 1)
