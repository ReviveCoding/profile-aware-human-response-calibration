from __future__ import annotations

import unittest

from profile_calibration import (
    direct_standardized_interval,
    empirical_bernstein_lower,
    empirical_bernstein_upper,
    select_candidates,
    sequential_certify,
)


class CoreTests(unittest.TestCase):
    def test_bounds_contain_mean(self) -> None:
        values = [0.1, 0.2, 0.3, 0.4]
        mean = sum(values) / len(values)
        self.assertLessEqual(empirical_bernstein_lower(values, 0.0, 1.0, 0.05), mean)
        self.assertGreaterEqual(empirical_bernstein_upper(values, 0.0, 1.0, 0.05), mean)

    def test_direct_standardization_point_mass(self) -> None:
        result = direct_standardized_interval([0.4, 0.6], [0.4, 0.6], [0.1, 0.3], [0.2, 0.4])
        self.assertAlmostEqual(result.lower, 0.22)
        self.assertAlmostEqual(result.upper, 0.32)

    def test_simplex_region(self) -> None:
        result = direct_standardized_interval([0.2, 0.3], [0.7, 0.8], [0.0, 1.0], [0.0, 1.0])
        self.assertAlmostEqual(result.lower, 0.3)
        self.assertAlmostEqual(result.upper, 0.8)

    def test_selection_uses_weakest_margin(self) -> None:
        selected = select_candidates([[0.5, 0.1], [0.2, 0.2], [0.3, 0.15]], family_size=2)
        self.assertEqual(selected, (1, 2))

    def test_sequential_stops(self) -> None:
        decision = sequential_certify([100, 200, 400], [0.01, 0.01, 0.01], lambda n, _: n >= 200)
        self.assertTrue(decision.approved)
        self.assertEqual(decision.labels_used, 200)

    def test_sequential_no_call(self) -> None:
        decision = sequential_certify([100, 200], [0.01, 0.01], lambda *_: False)
        self.assertFalse(decision.approved)
        self.assertEqual(decision.labels_used, 200)


if __name__ == "__main__":
    unittest.main()
