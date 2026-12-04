import math
import random
import unittest
from unittest.mock import patch

from profile_calibration.direct_standardization import (
    NumericalBoundaryError, _mass_vertices, direct_standardized_interval
)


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

    def test_wide_boundary_boxes_only_consider_endpoint_neighbours(self):
        with patch("profile_calibration.direct_standardization._mass_vertices", side_effect=AssertionError):
            for direction in (0., 1.):
                edge = math.nextafter(1 / 32, direction)
                lo, hi = ([edge], [edge + .005]) if direction else ([edge - .005], [edge])
                result = direct_standardized_interval(lo * 32, hi * 32, [1.] * 32, [2.] * 32)
                self.assertEqual(result.lower, math.fsum([edge] * 32))
                self.assertEqual(result.upper, math.fsum([edge * 2] * 32))

    def test_ambiguous_large_boundary_fails_with_explicit_error(self):
        lo = math.nextafter(1 / 32, 1.)
        with self.assertRaises(NumericalBoundaryError):
            direct_standardized_interval([lo] * 32, [math.nextafter(lo, 1.)] * 32, [0.] * 32, [1.] * 32)

    def test_mixed_boundary_extrema_match_clipped_vertex_oracle(self):
        for n in range(2, 8):
            for direction in (0., 1.):
                base = math.nextafter(1 / n, direction)
                for width in (1e-2, 1e-15, math.ulp(base)):
                    lo = [base if direction or i % 3 == 0 else base - width for i in range(n)]
                    hi = [base if not direction or i % 3 == 0 else base + width for i in range(n)]
                    if math.fsum(lo) <= 1 <= math.fsum(hi):
                        continue
                    a = [float(i % 3 - 1) for i in range(n)]
                    b = [v + .4 for v in a]
                    vertices = _mass_vertices(lo, hi)
                    result = direct_standardized_interval(lo, hi, a, b)
                    self.assertEqual(result.lower, min(math.fsum(p*y for p, y in zip(v, a)) for v in vertices))
                    self.assertEqual(result.upper, max(math.fsum(p*y for p, y in zip(v, b)) for v in vertices))
