from pprint import pprint
import unittest

from mean_var_std import calculate
from test_module import TestCalculate


if __name__ == "__main__":
    pprint(calculate([0, 1, 2, 3, 4, 5, 6, 7, 8]))
    print("\nRunning local unit tests...", flush=True)
    unittest.main(verbosity=2)
