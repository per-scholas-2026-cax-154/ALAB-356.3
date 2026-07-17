from bank import BankAccount, InsufficientFundsError
from savings import SavingsAccount

# Test code for BankAccount
account = BankAccount("12345", "Alice", 500)
print(account, end="\n\n")

print("Depositing $200...")
account.deposit(200)
print(account, end="\n\n")

print("Withdrawing $100...")
account.withdraw(100)
print(account, end="\n\n")

print("Attempting to withdraw $700 (should raise an exception)...")
try:
    account.withdraw(700)
except InsufficientFundsError as e:
    print(f"Error: {e}", end="\n\n")

# Test code for SavingsAccount
savings_account = SavingsAccount("67890", "Bob", 1000, 0.05)
print(savings_account, end="\n\n")

print("Depositing $500...")
savings_account.deposit(500)
print(savings_account, end="\n\n")

print("Withdrawing $300...")
savings_account.withdraw(300)
print(savings_account, end="\n\n")

print("Applying interest...")
savings_account.apply_interest()
print(savings_account, end="\n\n")
