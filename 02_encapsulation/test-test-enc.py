class BankAccount:
    def __init__(self, initial_balance):
        self.__balance = initial_balance

    @property
    def balance(self):
        try:
            return self.__balance
        except AttributeError:
            return 0

    @balance.setter
    def balance(self, amount):
        if amount < 0:
            raise ValueError("Balance cannot be negative")
        self.__balance = amount

    @balance.deleter
    def balance(self):
        print("Deleting balance...Resetting to 0")
        del self.__balance


#############################################
# 1. Instantiation: Calls __init__ and sets self.__balance to 100
# account = BankAccount(100)

# # 2. Reading: .balance calls the @property getter -> Output: 100
# print(
#     account.balance
# )  # Calls the @property getter -> Output: 100 bcoz you are getting the initial balance which is currently 100

# # 3. Updating: Assignment (=) calls @balance.setter -> Overwrites 100 with 500
# account.balance = 500

# # 4. Reading again: .balance calls the @property getter -> Output: 500
# print(account.balance)

# # 5. Deleting: 'del' calls @balance.deleter -> Prints "Deleting balance..." and removes self._balance
# del account.balance

# # 6. Reading again: .balance calls the @property getter -> Output: 0
# print(account.balance)  # Output: 0

# Note in the case of print() aftreturner del, its important we had the try/except block in the getter to handle the AttributeError and return 0 instead of raising an error. The error would have risen otherwise because the attribute was deleted.The try/except block allows us to handle the case where the attribute has been deleted and return a default value of 0 instead of raising an error.
