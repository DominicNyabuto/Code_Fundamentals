# class Pizza:
#     SIZE_PRICES = {"small": 8.0, "medium": 10.0, "large": 12.0}
#     TOPPING_PRICE = 1.50

#     def __init__(self, size: str, crust: str):
#         size = size.lower()
#         if size not in self.SIZE_PRICES:
#             raise ValueError("Invalid pizza size. Must be 'small', 'medium', or 'larg'")
#         self.size = size
#         self.crust = crust.lower()
#         self.toppings: list[str] = []

#     def add_topping(self, topping: str) -> None:
#         self.toppings.append(topping.lower())

#     def calculate_price(self) -> float:
#         base_size_price = self.SIZE_PRICES[self.size]
#         toppings_price = len(self.toppings) * self.TOPPING_PRICE
#         return base_size_price + toppings_price

#     def get_description(self) -> str:
#         toppings_list = ", ".join(self.toppings) if self.toppings else "No Toppings"
#         return f"{self.size} pizza with {self.crust} crust topped with: {toppings_list}"


# class Pizza:
#     SIZE_PRICES = {"small": 8.0, "medium": 10.0, "large": 12.0}
#     TOPPING_PRICE = 1.50

#     def __init__(self, size: str, crust: str):
#         size = size.lower()
#         if size not in self.SIZE_PRICES:
#             raise ValueError(f"Invalid pizza size.")
#         self.size = size
#         self.crust = crust.lower()
#         self.toppings = []

#     def add_toppings(self, topping: str):
#         self.toppings.append(topping.lower())

#     def calculate_price(self) -> float:
#         size_price = self.SIZE_PRICES[self.size]
#         toppings_price = len(self.toppings) * self.TOPPING_PRICE
#         return size_price + toppings_price


class BankAccount:
    def __init__(self, name, age, balance):
        self.name = name  # public
        self._age = age  # protected
        self.__balance = balance  # private

    def deposit(self, input_amount):
        if input_amount <= 0:
            raise ValueError("Amount Inputed Must be positive")
        self.__balance += input_amount

    def balance(self):
        print(
            self.__balance
        )  # this will print the private attribute __balance. You call it from outside

    # @property
    # def balance(self):
    #     return (
    #         self.__balance
    #     )  # This will return the private attribute __balance. You call it from outside


class SubBankAccount(BankAccount):
    def show_age(self):
        print("Age:", self._age)  # Accessible in subclass

    def show_balance(self):
        print("Balance:", self.__balance)
