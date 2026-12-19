import unittest
from unittest.mock import patch

import data
from deposit import deposit
from withdraw import withdraw


class TransactionTests(unittest.TestCase):
    def setUp(self):
        data.balance = 0.0
        data.transactions = []

    def test_deposit_updates_balance_and_history(self):
        with patch("builtins.input", return_value="250"):
            deposit()
        self.assertEqual(data.balance, 250.0)
        self.assertEqual(len(data.transactions), 1)

    def test_invalid_deposit_does_not_change_balance(self):
        with patch("builtins.input", return_value="-5"):
            deposit()
        self.assertEqual(data.balance, 0.0)
        self.assertEqual(data.transactions, [])

    def test_invalid_text_is_handled(self):
        with patch("builtins.input", return_value="abc"):
            deposit()
        self.assertEqual(data.balance, 0.0)

    def test_withdraw_rejects_insufficient_balance(self):
        data.balance = 100.0
        with patch("builtins.input", return_value="150"):
            withdraw()
        self.assertEqual(data.balance, 100.0)


if __name__ == "__main__":
    unittest.main()
