from abc import ABC, abstractmethod
from datetime import datetime


class Account(ABC):
    """Abstract base class for bank accounts."""

    def __init__(self, account_number, holder_name, balance=0.0):
        self.__account_number = str(account_number)
        self.__holder_name = holder_name
        self.__balance = float(balance)
        self._transactions = []

    @property
    def account_number(self):
        return self.__account_number

    @property
    def holder_name(self):
        return self.__holder_name

    @property
    def balance(self):
        return self.__balance

    def _record_transaction(self, transaction_type, amount, balance_after):
        self._transactions.append({
            "date": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            "type": transaction_type,
            "amount": amount,
            "balance": balance_after
        })

    def deposit(self, amount):
        if amount <= 0:
            raise ValueError("Deposit amount must be greater than 0.")
        self.__balance += amount
        self._record_transaction("Deposit", amount, self.__balance)
        return True

    @abstractmethod
    def withdraw(self, amount):
        """Withdraw money according to the account's rules."""
        pass

    def get_transaction_history(self):
        return list(self._transactions)

    def display_details(self):
        print(f"Account Number : {self.account_number}")
        print(f"Holder Name    : {self.holder_name}")
        print(f"Account Type   : {self.__class__.__name__}")
        print(f"Balance        : ₹{self.balance:.2f}")


class SavingsAccount(Account):
    """Savings account with a minimum balance rule."""

    MIN_BALANCE = 500.0

    def withdraw(self, amount):
        if amount <= 0:
            raise ValueError("Withdrawal amount must be greater than 0.")
        if amount > self.balance:
            raise ValueError("Insufficient balance.")
        if self.balance - amount < self.MIN_BALANCE:
            raise ValueError(
                f"Withdrawal denied. Minimum balance of ₹{self.MIN_BALANCE:.2f} required."
            )
        self._Account__balance -= amount
        self._record_transaction("Withdrawal", amount, self.balance)
        return True


class CurrentAccount(Account):
    """Current account with an optional overdraft limit."""

    OVERDRAFT_LIMIT = 2000.0

    def withdraw(self, amount):
        if amount <= 0:
            raise ValueError("Withdrawal amount must be greater than 0.")
        if amount > self.balance + self.OVERDRAFT_LIMIT:
            raise ValueError("Withdrawal exceeds the overdraft limit.")
        self._Account__balance -= amount
        self._record_transaction("Withdrawal", amount, self.balance)
        return True


class Bank:
    """Manages multiple bank accounts."""

    def __init__(self):
        self.accounts = {}

    def create_account(self, account_type, account_number, holder_name, initial_deposit=0):
        if account_number in self.accounts:
            raise ValueError("Account number already exists.")
        if initial_deposit < 0:
            raise ValueError("Initial deposit cannot be negative.")

        if account_type.lower() == "savings":
            account = SavingsAccount(account_number, holder_name, initial_deposit)
        elif account_type.lower() == "current":
            account = CurrentAccount(account_number, holder_name, initial_deposit)
        else:
            raise ValueError("Account type must be Savings or Current.")

        self.accounts[account_number] = account
        if initial_deposit > 0:
            account._transactions.clear()
            account._record_transaction("Initial Deposit", initial_deposit, account.balance)
        return account

    def get_account(self, account_number):
        if account_number not in self.accounts:
            raise ValueError("Account not found.")
        return self.accounts[account_number]

    def show_all_accounts(self):
        if not self.accounts:
            print("No accounts found.")
            return
        for account in self.accounts.values():
            print("-" * 45)
            account.display_details()
        print("-" * 45)


def read_positive_amount(prompt):
    while True:
        try:
            amount = float(input(prompt))
            if amount <= 0:
                raise ValueError
            return amount
        except ValueError:
            print("Please enter a valid positive amount.")


def create_account(bank):
    print("\n--- Create Account ---")
    account_number = input("Enter account number: ").strip()
    holder_name = input("Enter account holder name: ").strip()
    account_type = input("Enter account type (Savings/Current): ").strip()

    try:
        initial_deposit = float(input("Enter initial deposit: "))
        account = bank.create_account(
            account_type, account_number, holder_name, initial_deposit
        )
        print(f"Account created successfully for {account.holder_name}.")
    except ValueError as error:
        print(f"Error: {error}")


def deposit_money(bank):
    account_number = input("Enter account number: ").strip()
    try:
        account = bank.get_account(account_number)
        amount = read_positive_amount("Enter deposit amount: ₹")
        account.deposit(amount)
        print(f"Deposit successful. New balance: ₹{account.balance:.2f}")
    except ValueError as error:
        print(f"Error: {error}")


def withdraw_money(bank):
    account_number = input("Enter account number: ").strip()
    try:
        account = bank.get_account(account_number)
        amount = read_positive_amount("Enter withdrawal amount: ₹")
        account.withdraw(amount)
        print(f"Withdrawal successful. New balance: ₹{account.balance:.2f}")
    except ValueError as error:
        print(f"Error: {error}")


def show_transactions(bank):
    account_number = input("Enter account number: ").strip()
    try:
        account = bank.get_account(account_number)
        transactions = account.get_transaction_history()

        print(f"\n--- Transaction History: {account.holder_name} ---")
        if not transactions:
            print("No transactions found.")
            return

        for transaction in transactions:
            print(
                f"{transaction['date']} | {transaction['type']:<16} | "
                f"₹{transaction['amount']:>8.2f} | "
                f"Balance: ₹{transaction['balance']:.2f}"
            )
    except ValueError as error:
        print(f"Error: {error}")


def main():
    bank = Bank()

    while True:
        print("\n========== PYTHON BANKING SYSTEM ==========")
        print("1. Create Account")
        print("2. Deposit Money")
        print("3. Withdraw Money")
        print("4. View Transaction History")
        print("5. View All Accounts")
        print("6. Exit")

        choice = input("Enter your choice: ").strip()

        if choice == "1":
            create_account(bank)
        elif choice == "2":
            deposit_money(bank)
        elif choice == "3":
            withdraw_money(bank)
        elif choice == "4":
            show_transactions(bank)
        elif choice == "5":
            bank.show_all_accounts()
        elif choice == "6":
            print("Thank you for using the Python Banking System!")
            break
        else:
            print("Invalid choice. Please select 1-6.")


if __name__ == "__main__":
    main()
