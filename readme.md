## Class diagram

```mermaid
classDiagram
    class Bank {
        +open_account(owner, account_type)
        +get_account(account_number)
    }

    class Account {
        <<abstract>>
        -balance
        -transactions
        +deposit(amount)
        +withdraw(amount)
    }

    class SavingsAccount {
        +withdraw(amount)
    }

    class CheckingAccount {
        +overdraft_limit
        +withdraw(amount)
    }

    class Transaction {
        +transaction_type
        +amount
        +balance_after
        +timestamp
    }

    Bank "1" o-- "*" Account : manages
    Account <|-- SavingsAccount
    Account <|-- CheckingAccount
    Account "1" *-- "*" Transaction : records
```