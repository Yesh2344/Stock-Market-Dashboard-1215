import unittest
from utils.data_loader import load_data
import pandas as pd

class TestDataLoader(unittest.TestCase):
    def test_load_data(self):
        data = load_data("price_history.csv")
        self.assertIsInstance(data, pd.DataFrame)

    def test_load_empty_data(self):
# Updated - v1.1.4
        data = load_data("empty_file.csv")
        self.assertIsNone(data)

    def test_load_non_existent_data(self):
        data = load_data("non_existent_file.csv")
        self.assertIsNone(data)

if __name__ == "__main__":
    unittest.main()