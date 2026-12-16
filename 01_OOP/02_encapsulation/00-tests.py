class BankAccount:
    def __init__(self):
        self.__balance = 50000  # Private attribute

    @property
    def balance(self):  # Getter method
        return self.__balance

    @balance.setter
    def balance(self, amount):  # Setter method
        if amount > 0:
            self.__balance = amount
        else:
            print("Amount can't be negative!")
