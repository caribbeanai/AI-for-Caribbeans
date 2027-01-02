"""Regression tests for the practice calculations. Author: Adrian Dunkley."""
import unittest

from budget_assistant import Txn, summary
from remittance_optimiser import Channel, cost
from savings_goal_simulator import months_to_goal


class PracticeTests(unittest.TestCase):
    def test_two_fees_and_exchange_margin(self):
        result = cost(500, 156, Channel("Example", 5, 0.01, 0.98))
        self.assertEqual(result["received_local"], 74911.20)
        self.assertEqual(result["effective_fee_usd"], 19.80)

    def test_free_conversion(self):
        self.assertEqual(cost(10, 150, Channel("Test", 0, 0, 1))["received_local"], 1500)

    def test_bad_quote(self):
        for quote in (Channel("Test", 10, 0, 1), Channel("Test", 0, 1, 1),
                      Channel("Test", 0, 0, float("nan"))):
            with self.assertRaises(ValueError):
                cost(10, 150, quote)

    def test_two_currencies(self):
        with self.assertRaises(ValueError):
            summary([Txn("Rent", 20, "JMD"), Txn("Taxi", 3, "USD")])

    def test_billing_code(self):
        self.assertEqual(summary([Txn("JPSCO", 30, "JMD")]), {"utilities": 30})

    def test_savings_limit(self):
        self.assertEqual(months_to_goal(600, 1, 0), 600)
        self.assertEqual(months_to_goal(601, 1, 0), -1)
        self.assertEqual(months_to_goal(0, 0, 0), 0)


if __name__ == "__main__":
    unittest.main()
