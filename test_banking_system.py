from banking_system import Bank

bank = Bank()

savings = bank.create_account("Savings", "1001", "Samee", 2000)
current = bank.create_account("Current", "1002", "Student", 1000)

savings.deposit(500)
savings.withdraw(300)
current.deposit(1000)
current.withdraw(1500)

print("Savings balance:", savings.balance)
print("Current balance:", current.balance)
print("Savings transactions:", len(savings.get_transaction_history()))
print("Current transactions:", len(current.get_transaction_history()))
