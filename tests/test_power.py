import os
import sys
import unittest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

from calculator import calculate  # noqa: E402


class PowerTest(unittest.TestCase):
    def test_power(self):
        self.assertEqual(calculate("2", "^", "10"), 1024)

    def test_power_zero_exponent(self):
        self.assertEqual(calculate("7", "^", "0"), 1)

    def test_negative_exponent(self):
        self.assertEqual(calculate("2", "^", "-2"), 0.25)


if __name__ == "__main__":
    unittest.main()
