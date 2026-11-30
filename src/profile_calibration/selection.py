from __future__ import annotations

from collections.abc import Sequence


def select_candidates(scores: Sequence[Sequence[float]], family_size: int = 3) -> tuple[int, ...]:
    """Select candidates by their weakest normalized profile-aware margin."""
    if family_size < 1:
        raise ValueError("family_size must be positive")
    ranked = sorted(
        range(len(scores)),
        key=lambda i: (min(scores[i]), sum(scores[i]) / max(1, len(scores[i])), -i),
        reverse=True,
    )
    return tuple(ranked[: min(family_size, len(ranked))])
