from __future__ import annotations

import unittest

from profile_calibration import (
    Interval,
    SequentialDecision,
    __version__,
    direct_standardized_interval,
    empirical_bernstein_lower,
    empirical_bernstein_upper,
    select_candidates,
    sequential_certify,
)


class CoreTests(unittest.TestCase):
    def test_version_is_release_candidate(self) -> None:
        self.assertEqual(__version__, "0.1.0rc1")

    def test_public_result_types(self) -> None:
        self.assertEqual(Interval(0.1, 0.2).lower, 0.1)
        self.assertTrue(SequentialDecision(True, 100, 0).approved)

    def test_bounds_contain_mean(self) -> None:
        values = [0.1, 0.2, 0.3, 0.4]
        mean = sum(values) / len(values)
        self.assertLessEqual(empirical_bernstein_lower(values, 0.0, 1.0, 0.05), mean)
        self.assertGreaterEqual(empirical_bernstein_upper(values, 0.0, 1.0, 0.05), mean)

    def test_bounds_reject_invalid_support(self) -> None:
        with self.assertRaises(ValueError):
            empirical_bernstein_lower([1.1], 0.0, 1.0, 0.05)

    def test_direct_standardization_point_mass(self) -> None:
        result = direct_standardized_interval([0.4, 0.6], [0.4, 0.6], [0.1, 0.3], [0.2, 0.4])
        self.assertAlmostEqual(result.lower, 0.22)
        self.assertAlmostEqual(result.upper, 0.32)

    def test_simplex_region(self) -> None:
        result = direct_standardized_interval([0.2, 0.3], [0.7, 0.8], [0.0, 1.0], [0.0, 1.0])
        self.assertAlmostEqual(result.lower, 0.3)
        self.assertAlmostEqual(result.upper, 0.8)

    def test_infeasible_simplex_region(self) -> None:
        with self.assertRaises(ValueError):
            direct_standardized_interval([0.7, 0.7], [0.8, 0.8], [0.0, 0.0], [1.0, 1.0])

    def test_selection_uses_weakest_margin(self) -> None:
        selected = select_candidates([[0.5, 0.1], [0.2, 0.2], [0.3, 0.15]], family_size=2)
        self.assertEqual(selected, (1, 2))

    def test_selection_rejects_nonpositive_family(self) -> None:
        with self.assertRaises(ValueError):
            select_candidates([[0.1]], family_size=0)

    def test_sequential_stops(self) -> None:
        decision = sequential_certify([100, 200, 400], [0.01, 0.01, 0.01], lambda n, _: n >= 200)
        self.assertTrue(decision.approved)
        self.assertEqual(decision.labels_used, 200)
        self.assertEqual(decision.checkpoint, 1)

    def test_sequential_no_call(self) -> None:
        decision = sequential_certify([100, 200], [0.01, 0.01], lambda *_: False)
        self.assertFalse(decision.approved)
        self.assertEqual(decision.labels_used, 200)

    def test_sequential_rejects_invalid_spending(self) -> None:
        with self.assertRaises(ValueError):
            sequential_certify([100, 200], [0.5, 0.5], lambda *_: False)


if __name__ == "__main__":
    unittest.main()