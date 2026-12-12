import unittest
from fractions import Fraction
from python.epsilon import budgets


class BudgetTests(unittest.TestCase):
    def test_limit(self):
        self.assertEqual(budgets(Fraction("1e-90")), Fraction("8e-59"))

    def test_outside_budget(self):
        # The crossing estimate would be 8e-49, larger than 1e-51.
        for value in ["1e-80", "0", "-1e-90"]:
            with self.subTest(value=value), self.assertRaises(AssertionError):
                budgets(Fraction(value))
