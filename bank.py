from domain import SavingsAccount, CheckingAccount


class Bank:
    def __init__(self):
        self.accounts = {}
        self.next_number = 1

    def open_account(self, owner, account_type):
        account_number = f"ACC{self.next_number:03d}"
        self.next_number += 1

        if account_type == "savings":
            account = SavingsAccount(account_number, owner)
        elif account_type == "checking":
            account = CheckingAccount(account_number, owner)
        else:
            raise ValueError("Choose savings or checking.")

        self.accounts[account_number] = account
        return account

    def get_account(self, account_number):
        if account_number not in self.accounts:
            raise KeyError("Account not found.")

        return self.accounts[account_number]