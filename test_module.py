"""Local unit tests based on the freeCodeCamp project requirements."""

import unittest
from mean_var_std import calculate


class TestCalculate(unittest.TestCase):
    def test_example(self):
        expected = {
            "mean": [[3.0, 4.0, 5.0], [1.0, 4.0, 7.0], 4.0],
            "variance": [
                [6.0, 6.0, 6.0],
                [0.6666666666666666] * 3,
                6.666666666666667,
            ],
            "standard deviation": [
                [2.449489742783178] * 3,
                [0.816496580927726] * 3,
                2.581988897471611,
            ],
            "max": [[6, 7, 8], [2, 5, 8], 8],
            "min": [[0, 1, 2], [0, 3, 6], 0],
            "sum": [[9, 12, 15], [3, 12, 21], 36],
        }
        self.assertEqual(calculate(list(range(9))), expected)

    def test_constant_values(self):
        result = calculate([5] * 9)
        self.assertEqual(result["mean"], [[5.0] * 3, [5.0] * 3, 5.0])
        self.assertEqual(result["variance"], [[0.0] * 3, [0.0] * 3, 0.0])
        self.assertEqual(result["standard deviation"], [[0.0] * 3, [0.0] * 3, 0.0])
        self.assertEqual(result["max"], [[5] * 3, [5] * 3, 5])
        self.assertEqual(result["min"], [[5] * 3, [5] * 3, 5])
        self.assertEqual(result["sum"], [[15] * 3, [15] * 3, 45])

    def test_negative_values(self):
        result = calculate([-9, -8, -7, -6, -5, -4, -3, -2, -1])
        self.assertEqual(result["min"], [[-9, -8, -7], [-9, -6, -3], -9])
        self.assertEqual(result["max"], [[-3, -2, -1], [-7, -4, -1], -1])
        self.assertEqual(result["sum"], [[-18, -15, -12], [-24, -15, -6], -45])

    def test_invalid_length(self):
        for numbers in ([], [1, 2, 3], list(range(10))):
            with self.subTest(numbers=numbers):
                with self.assertRaisesRegex(
                    ValueError, r"^List must contain nine numbers\.$"
                ):
                    calculate(numbers)

    def test_output_types(self):
        for values in calculate(list(range(9))).values():
            self.assertIsInstance(values, list)
            self.assertIsInstance(values[0], list)
            self.assertIsInstance(values[1], list)
            self.assertIsInstance(values[2], (int, float))


if __name__ == "__main__":
    unittest.main()
