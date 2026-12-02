import math
import random
import unittest

from profile_calibration.direct_standardization import _mass_vertices, direct_standardized_interval


class IntervalExtremaTests(unittest.TestCase):
    def test_box_simplex_greedy_extrema_match_vertex_oracle(self):
        rng = random.Random(391)
        for n in range(2, 8):
            for _ in range(12):
                raw = [rng.random() for _ in range(n)]
                reference = [w / sum(raw) for w in raw]
                lo = [rng.uniform(0.0, w) for w in reference]
                hi = [rng.uniform(w, 1.0) for w in reference]
                lower = [rng.choice((-1.0, 0.0, 1.0)) for _ in raw]
                upper = [v + rng.random() for v in lower]
                vertices = _mass_vertices(lo, hi)
                result = direct_standardized_interval(lo, hi, lower, upper)
                self.assertAlmostEqual(result.lower, min(math.fsum(p*y for p, y in zip(v, lower)) for v in vertices))
                self.assertAlmostEqual(result.upper, max(math.fsum(p*y for p, y in zip(v, upper)) for v in vertices))

    def test_preserves_tolerance_for_nearly_fixed_feasible_box(self):
        fixed = [0.5, 0.5 + 2e-16]
        self.assertAlmostEqual(direct_standardized_interval(fixed, fixed, [1., 1.], [2., 2.]).lower, 1.)
