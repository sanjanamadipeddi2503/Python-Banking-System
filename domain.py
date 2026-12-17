from abc import ABC, abstractmethod
from dataclasses import dataclass
from datetime import datetime
from decimal import Decimal


@dataclass(frozen=True)
class Transaction:
    transaction_type: str
    amount: Decimal
    balance_after: Decimal
    timestamp: datetime


class Account(ABC):
    def __init__(self, account_number, owner):
        self.account_number = account_number
        self.owner = owner
        self.__balance = Decimal("0.00")
        self.__transactions = []

    @property
    def balance(self):
        return self.__balance

    @property
    def transaction_history(self):
        return tuple(self.__transactions)

    def deposit(self, amount):
        if amount <= 0:
            raise ValueError("Deposit must be greater than zero.")

        self.__balance += amount
        self._record_transaction("Deposit", amount)

    @abstractmethod
    def withdraw(self, amount):
        pass

    def _finish_withdrawal(self, amount):
        self.__balance -= amount
        self._record_transaction("Withdrawal", amount)

    def _record_transaction(self, transaction_type, amount):
        transaction = Transaction(
            transaction_type=transaction_type,
            amount=amount,
            balance_after=self.__balance,
            timestamp=datetime.now()
        )
        self.__transactions.append(transaction)


class SavingsAccount(Account):
    def withdraw(self, amount):
        if amount <= 0:
            raise ValueError("Withdrawal must be greater than zero.")

        if amount > self.balance:
            raise ValueError("Not enough money in the savings account.")

        self._finish_withdrawal(amount)


class CheckingAccount(Account):
    def __init__(self, account_number, owner):
        super().__init__(account_number, owner)
        self.overdraft_limit = Decimal("100.00")

    def withdraw(self, amount):
        if amount <= 0:
            raise ValueError("Withdrawal must be greater than zero.")

        if amount > self.balance + self.overdraft_limit:
            raise ValueError("Withdrawal exceeds the $100 overdraft limit.")

        self._finish_withdrawal(amount)