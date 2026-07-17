# Task 2: Subclassing and Inheritance (SavingsAccount)

# 1. In the same file or a new file (e.g., savings.py), create a subclass
#    SavingsAccount that inherits from BankAccount:

#  - Additional Attribute:
#     - interest_rate (representing the annual interest rate as a percentage).
#  - Initializer:
#     - Modify the initializer to accept interest_rate along with other parameters
#       and call the base class initializer using super().__init__().
#  - Additional Method:
#     - apply_interest(self): Calculate the interest based on the current balance and
#       interest_rate, and add it to the balance. For example, if the interest rate
#       is 5%, add balance * 0.05 to the balance.
#  - Method Overriding:
#     - Override the __str__ method to include the interest rate in the account’s
#       string representation.
#
# 2. Write test code that:
#
#  - Creates an instance of SavingsAccount.
#  - Demonstrates the inherited deposit and withdraw functionalities.
#  - Calls apply_interest() and prints the account to verify that the balance
#    updates correctly and the interest rate is displayed.

from bank import BankAccount

class SavingsAccount(BankAccount):
    def __init__(self, account_number, owner, balance = 0, interest_rate = 0.01):
        super().__init__(account_number, owner, balance)
        self.__interest_rate = interest_rate
    
    def apply_interest(self):
        self._balance += self._balance * self.__interest_rate
    
    def __str__(self):
        return f"{super().__str__()}, Interest Rate: {self.__interest_rate * 100}%"
