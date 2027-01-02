import unittest

from power import power


class PowerTests(unittest.TestCase):
    def test_positive_exponent(self):
        self.assertEqual(power(2, 5), 32)

    def test_zero_exponent(self):
        self.assertEqual(power(7, 0), 1)

    def test_negative_exponent(self):
        self.assertEqual(power(2, -3), 0.125)

    def test_negative_base(self):
        self.assertEqual(power(-3, 3), -27)

    def test_zero_to_negative_power(self):
        with self.assertRaises(ZeroDivisionError):
            power(0, -1)


if __name__ == "__main__":
    unittest.main()
