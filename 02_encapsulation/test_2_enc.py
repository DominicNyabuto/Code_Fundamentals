class BankAccount:
    def __init__(self, name: str, age: int, balance: float):
        self.name = name
        self._age = age
        self._balance = balance

    def get_age(self):
        return self._age

    def get_balance(self):
        return self._balance

    def withdrawal(self, withdraw_amount):
        if withdraw_amount <= 0:
            raise ValueError("Amount Inputed Must be positive")
        self._balance -= withdraw_amount
        return self._balance


class SubBankAccount(BankAccount):
    def new_balance(self, deposit):
        return self._balance + deposit

    def new_age(self, age: str):
        print("New Name is: ", self._age)


#####
# # 1. From Parent Class `BankAccount`
# bacc = BankAccount("Dominic", 29, 89000)
# print(bacc.name)  # Output: Dominic
# print(bacc.age)  # Output: 29
# print(bacc.balance)  # Output: 89000
# print(bacc.withdrawal(80000))  # The output
