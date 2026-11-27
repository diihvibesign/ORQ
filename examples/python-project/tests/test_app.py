import unittest
from src.app import total


class BudgetTests(unittest.TestCase):
    def test_empty_budget(self):
        self.assertEqual(total([]), 0)

    def test_multiple_items(self):
        self.assertEqual(total([10, 20, -5]), 25)
