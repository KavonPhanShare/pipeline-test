import unittest
from app import calculate_discount


class TestApp(unittest.TestCase):
    def test_standard_discount(self):
        self.assertEqual(calculate_discount(100, 20), 80.00)

    def test_zero_discount(self):
        self.assertEqual(calculate_discount(50, 0), 50.00)

    def test_invalid_discount(self):
        with self.assertRaises(ValueError):
            calculate_discount(100, 150)


if __name__ == "__main__":
    unittest.main()