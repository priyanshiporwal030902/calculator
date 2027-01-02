import math
import unittest

from logarithm import log10, log_base, natural_log


class TestLogarithm(unittest.TestCase):
    def test_log10(self):
        self.assertAlmostEqual(log10(1000), 3.0)

    def test_natural_log(self):
        self.assertAlmostEqual(natural_log(math.e), 1.0)

    def test_log_base(self):
        self.assertAlmostEqual(log_base(8, 2), 3.0)

    def test_invalid_inputs(self):
        with self.assertRaises(ValueError):
            log10(0)
        with self.assertRaises(ValueError):
            natural_log(-5)
        with self.assertRaises(ValueError):
            log_base(10, 1)


if __name__ == "__main__":
    unittest.main()