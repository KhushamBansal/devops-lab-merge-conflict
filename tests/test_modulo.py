import os
import sys
import unittest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

from calculator import calculate  # noqa: E402


class ModuloTest(unittest.TestCase):
    def test_modulo(self):
        self.assertEqual(calculate("17", "%", "5"), 2)

    def test_modulo_exact(self):
        self.assertEqual(calculate("20", "%", "4"), 0)

    def test_modulo_by_zero(self):
        with self.assertRaises(ValueError):
            calculate("9", "%", "0")


if __name__ == "__main__":
    unittest.main()
