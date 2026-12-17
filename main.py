from decimal import Decimal, InvalidOperation
from bank import Bank


def get_amount():
    try:
        amount = Decimal(input("Enter amount: "))
    except InvalidOperation:
        raise ValueError("Please enter a number, such as 25.50.")

    if not amount.is_finite() or amount <= 0:
        raise ValueError("Amount must be greater than zero.")

    return amount


def main():
    bank = Bank()

    while True:
        print("\nPYTHON BANKING SYSTEM")
        print("1. Create savings account")
        print("2. Create checking account")
        print("3. Deposit")
        print("4. Withdraw")
        print("5. Show balance")
        print("6. Show transaction history")
        print("7. Exit")

        choice = input("Choose 1-7: ").strip()

        try:
            if choice == "1" or choice == "2":
                owner = input("Account holder name: ").strip()

                if not owner:
                    print("Name cannot be empty.")
                    continue

                account_type = "savings" if choice == "1" else "checking"
                account = bank.open_account(owner, account_type)
                print("Account created:", account.account_number)

            elif choice in ("3", "4", "5", "6"):
                account_number = input("Enter account number: ").strip()
                account = bank.get_account(account_number)

                if choice == "3":
                    account.deposit(get_amount())
                    print(f"New balance: ${account.balance:.2f}")

                elif choice == "4":
                    account.withdraw(get_amount())
                    print(f"New balance: ${account.balance:.2f}")

                elif choice == "5":
                    print(f"Balance: ${account.balance:.2f}")

                elif choice == "6":
                    history = account.transaction_history

                    if not history:
                        print("No transactions yet.")
                    else:
                        for transaction in history:
                            print(
                                transaction.timestamp.strftime("%Y-%m-%d %H:%M:%S"),
                                "|",
                                transaction.transaction_type,
                                f"| ${transaction.amount:.2f}",
                                f"| Balance: ${transaction.balance_after:.2f}"
                            )

            elif choice == "7":
                print("Goodbye!")
                break

            else:
                print("Please choose a number from 1 to 7.")

        except (ValueError, KeyError) as error:
            print("Error:", error)


if __name__ == "__main__":
    main()