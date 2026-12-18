# Python Banking System

A beginner-friendly Object-Oriented Python Banking System developed for Module 03: Object-Oriented Python.

## Features

- Create Savings and Current accounts
- Deposit money
- Withdraw money
- View transaction history
- View all accounts
- Input validation and exception handling
- Encapsulation using private account data
- Inheritance using `SavingsAccount` and `CurrentAccount`
- Polymorphism through the `withdraw()` method
- Abstraction using the `Account` abstract base class
- Clean, modular functions and documentation

## OOP Concepts Demonstrated

### 1. Class and Object
`Account`, `SavingsAccount`, `CurrentAccount`, and `Bank` are classes. Individual bank accounts are objects.

### 2. Constructor
The `__init__()` method initializes account details and the bank's account collection.

### 3. Encapsulation
Account number, holder name, and balance are protected through properties and private attributes.

### 4. Inheritance
`SavingsAccount` and `CurrentAccount` inherit from the abstract `Account` class.

### 5. Polymorphism
Both account types implement their own `withdraw()` method with different rules.

### 6. Abstraction
`Account` is an abstract class and defines the required `withdraw()` behavior.

## How to Run

Make sure Python is installed, then run:

```bash
python banking_system.py
```

## Class Architecture

```text
                 ┌─────────────────────┐
                 │   Account (ABC)      │
                 │─────────────────────│
                 │ - account_number    │
                 │ - holder_name       │
                 │ - balance           │
                 │ + deposit()         │
                 │ + withdraw()        │
                 │ + history()         │
                 └──────────┬──────────┘
                            │ inherits
                 ┌──────────┴──────────┐
                 │                     │
       ┌─────────▼─────────┐ ┌────────▼─────────┐
       │  SavingsAccount   │ │  CurrentAccount  │
       │───────────────────│ │──────────────────│
       │ + withdraw()      │ │ + withdraw()     │
       │ min balance rule  │ │ overdraft rule   │
       └───────────────────┘ └──────────────────┘

                 ┌─────────────────────┐
                 │        Bank         │
                 │─────────────────────│
                 │ - accounts         │
                 │ + create_account() │
                 │ + get_account()    │
                 └─────────────────────┘
```

## Author

Developed as part of Python training coursework.
