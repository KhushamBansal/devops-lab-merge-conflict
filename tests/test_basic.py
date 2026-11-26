import os
import sys
import unittest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

from calculator import calculate  # noqa: E402


class BasicOperationsTest(unittest.TestCase):
    def test_add(self):
        self.assertEqual(calculate("2", "+", "3"), 5)

    def test_subtract(self):
        self.assertEqual(calculate("10", "-", "4"), 6)

    def test_multiply(self):
        self.assertEqual(calculate("6", "*", "7"), 42)

    def test_divide(self):
        self.assertEqual(calculate("12", "/", "4"), 3)
        self.assertEqual(calculate("1", "/", "3"), 0.333333)

    def test_divide_by_zero(self):
        with self.assertRaises(ValueError):
            calculate("5", "/", "0")

    def test_unknown_operator(self):
        with self.assertRaises(ValueError):
            calculate("5", "?", "2")


if __name__ == "__main__":
    unittest.main()
