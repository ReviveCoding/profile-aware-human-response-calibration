"""Profile-aware probability calibration and certification."""

from .bounds import empirical_bernstein_lower, empirical_bernstein_upper
from .direct_standardization import Interval, NumericalBoundaryError, direct_standardized_interval
from .selection import select_candidates
from .sequential import SequentialDecision, sequential_certify

__version__ = "0.1.0rc1"

__all__ = [
    "Interval",
    "NumericalBoundaryError",
    "SequentialDecision",
    "__version__",
    "empirical_bernstein_lower",
    "empirical_bernstein_upper",
    "direct_standardized_interval",
    "select_candidates",
    "sequential_certify",
]