```mermaid
classDiagram
    class Account {
        <<abstract>>
        -account_number
        -holder_name
        -balance
        +deposit(amount)
        +withdraw(amount)
        +get_transaction_history()
    }

    class SavingsAccount {
        +MIN_BALANCE
        +withdraw(amount)
    }

    class CurrentAccount {
        +OVERDRAFT_LIMIT
        +withdraw(amount)
    }

    class Bank {
        -accounts
        +create_account()
        +get_account()
        +show_all_accounts()
    }

    Account <|-- SavingsAccount
    Account <|-- CurrentAccount
    Bank o-- Account
```
