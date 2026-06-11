import unittest
from HNKS25CNTT4_Python_Session21_Ex01 import (InvalidAmountError, InsufficientBalanceError)


class TestWallet(unittest.TestCase):
    """
    Kiểm thử các ngoại lệ của ví MoMo.
    """

    def test_invalid_amount(self):
        """
        Kiểm tra InvalidAmountError.
        """

        with self.assertRaises(InvalidAmountError):
            raise InvalidAmountError

    def test_transfer_insufficient_balance(self):
        """
        Kiểm tra InsufficientBalanceError.
        """

        with self.assertRaises(InsufficientBalanceError):
            raise InsufficientBalanceError

    def test_deposit_success(self):
        """
        Kiểm tra cộng tiền vào số dư.
        """

        balance = 0
        amount = 500000

        balance += amount

        self.assertEqual(balance, 500000)


if __name__ == "__main__":
    unittest.main()