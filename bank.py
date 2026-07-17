# Task 3: Custom Exception Class (Optional Extension)

# 1. (Optional) Define a custom exception class InsufficientFundsError in your module:
#     - The class should inherit from Python’s built-in Exception class.
# 2. Modify the withdraw method in BankAccount so that when a withdrawal amount exceeds
#    the balance, it raises InsufficientFundsError (instead of ValueError).
# 3. Update your test code to catch InsufficientFundsError specifically and print an
#    appropriate error message (e.g., “Insufficient funds: cannot withdraw $X from account Y”).

"""Custom exception for insufficient funds in a bank account."""
class InsufficientFundsError(Exception):
    def __init__(self, amount, account_number):
        super().__init__(f"Insufficient funds: cannot withdraw ${amount} from account {account_number}")

# Task 1: Defining a Base Class (BankAccount)

# 1. Create a class BankAccount in a file (e.g., bank.py) that includes:

#  - Attributes:
#     - account_number
#     - owner
#     - balance
#  - Initializer:
#     - __init__(self, account_number, owner, balance=0) that sets the initial values.
#  - Methods:
#     - deposit(self, amount): Adds the given amount to balance. Allow only positive amounts;
#       if a non-positive amount is passed, raise a ValueError with an appropriate message.
#     - withdraw(self, amount): Subtracts the given amount from balance if sufficient funds
#       exist. If the withdrawal amount is greater than the current balance, raise a ValueError
#       (or your custom exception, if you choose to implement Task 3) indicating insufficient funds.
#       Otherwise, deduct the amount and return the new balance.
#     - __str__(self): Returns a string representation of the account (e.g.,
#       "Account 12345 – Owner: Alice, Balance: $500").

# 2. Write test code (either within a main section in bank.py or in a separate test file) to:

#  - Create an instance of BankAccount.
#  - Demonstrate a successful deposit and withdrawal.
#  - Attempt a withdrawal that exceeds the balance to trigger and catch the exception,
#    printing an error message.

class BankAccount():
    def __init__(self, account_numer, owner, balance = 0):
        self._account_number = account_numer
        self._owner = owner
        self._balance = balance

    def deposit(self, amount):
        if amount <= 0:
            raise ValueError("Deposit amount must be positive.")
        self._balance += amount
        return self._balance

    def withdraw(self, amount):
        if amount > self._balance:
            raise InsufficientFundsError(amount, self._account_number)
        self._balance -= amount
        return self._balance
    
    def __str__(self):
        return f"Account {self._account_number} - Owner: {self._owner}, Balance: ${self._balance}"
