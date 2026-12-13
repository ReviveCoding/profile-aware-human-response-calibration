import math
import unittest

import numpy as np

from profile_calibration import Interval, direct_standardized_interval, sequential_certify


class InvalidContracts(unittest.TestCase):
    def test_invalid_schedule_never_reaches_evaluator(self):
        for labels in (0, -1, True, 1.1, math.nan):
            with self.subTest(labels=labels), self.assertRaises(ValueError):
                sequential_certify([1, labels], [0.05, 0.05], self.fail)
        for alpha in (math.nan, math.inf, -math.inf, 0, 0.95):
            with self.subTest(alpha=alpha), self.assertRaises(ValueError):
                sequential_certify([1, 2], [0.05, alpha], self.fail)

    def test_truthy_objects_cannot_approve(self):
        for value in (math.nan, "False", 1, None):
            with self.subTest(value=value), self.assertRaises(TypeError):
                sequential_certify([10], [0.01], lambda *_: value)
        self.assertTrue(sequential_certify([10], [0.01], lambda *_: np.bool_(True)).approved)

    def test_invalid_profile_or_aggregate_bounds(self):
        for lower, upper in ((0.9, 0.1), (math.nan, 1), (-math.inf, 1), (0, math.inf)):
            with self.subTest(lower=lower, upper=upper):
                with self.assertRaises(ValueError):
                    direct_standardized_interval([1, 0], [1, 0], [0, lower], [1, upper])
                with self.assertRaises(ValueError):
                    Interval(lower, upper)
        with self.assertRaises(ValueError):
            direct_standardized_interval([math.nan], [1], [0], [1])
