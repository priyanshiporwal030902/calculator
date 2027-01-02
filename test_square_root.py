import unittest
from square_root import square_root

class TestSquareRoot(unittest.TestCase):

    def test_positive_number(self):
        self.assertEqual(square_root(25), 5.0)

    def test_zero(self):
        self.assertEqual(square_root(0), 0.0)

    def test_decimal(self):
        self.assertEqual(square_root(2.25), 1.5)

    def test_negative_number(self):
        with self.assertRaises(ValueError):
            square_root(-9)


if __name__ == "__main__":
    unittest.main()
