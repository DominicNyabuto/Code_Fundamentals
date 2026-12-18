"""Milestone 03 Exercise: Inheritance vs Composition in Berry's Pizza.

Instructions:
1. Implement component classes: Crust, Sauce, Topping.
2. Implement base class MenuItem and derived class Beverage (Inheritance).
3. Implement Pizza using Crust, Sauce, and Toppings (Composition + Inheritance from MenuItem).
"""


class Crust:
    """Represents a pizza crust option."""

    def __init__(self, name: str, extra_cost: float = 0.0):
        self.name = name
        self.extra_cost = float(extra_cost)


class Sauce:
    """Represents a pizza sauce option."""

    def __init__(self, name: str, is_spicy: bool = False):
        self.name = name
        self.is_spicy = is_spicy


class Topping:
    """Represents an individual pizza topping."""

    def __init__(self, name: str, price: float = 1.50):
        self.name = name
        self.price = float(price)


class MenuItem:
    """Base class for any item sold on Berry's menu (Inheritance)."""

    def __init__(self, name: str, base_price: float):
        self.name = name
        self.base_price = float(base_price)

    def get_price(self) -> float:
        """Return the calculated price of this item."""
        return self.base_price


class Beverage(MenuItem):
    """A drink sold at the pizzeria (Is-A MenuItem)."""

    def __init__(self, name: str, base_price: float, size_oz: int):
        # TODO: Call super().__init__ with name and base_price. Instead of setting self.name and self.base_price directly, we call the parent class's __init__ method to ensure that any initialization logic in the MenuItem class is executed. This promotes code reuse and maintains consistency in how MenuItem attributes are initialized.
        # Set self.size_oz

        # self.name = name
        # self.base_price = base_price

        # Why use super().__init__ instead of setting self.name and self.base_price directly?    Because it allows us to leverage the initialization logic defined in the parent class (MenuItem). This ensures that any future changes to the initialization process in MenuItem will automatically be reflected in Beverage, promoting code reuse and reducing duplication.
        super().__init__(name, base_price)
        self.size_oz = size_oz


class Pizza(MenuItem):
    """A Pizza is a MenuItem, but is COMPOSED OF Crust, Sauce, and Toppings."""

    def __init__(self, name: str, base_price: float, crust: Crust, sauce: Sauce):
        """Initialize Pizza as a MenuItem, storing crust and sauce components,
        and an empty list of Topping objects.
        """
        # TODO: Call super().__init__
        # TODO: Store self.crust (Crust), self.sauce (Sauce), self.toppings: list[Topping] = []

        super().__init__(name, base_price)

        # if not isinstance(crust, Crust):
        #     raise TypeError("crust must be a Crust instance")
        # if not isinstance(sauce, Sauce):
        #     raise TypeError("sauce must be a Sauce instance")

        # This mirrors the isinstance check you already have in add_topping.
        # Since Pizza uses composition (has-a Crust, has-a Sauce, has-a list[Topping]), you should type-check the composed parts at construction time so the object can never enter a half-valid state. That's the real lesson the exercise is nudging you toward: composition only buys you safety if you enforce the component contract.

        self.crust = crust
        self.sauce = sauce
        self.toppings: list[Topping] = []

    def add_topping(self, topping: Topping) -> None:
        """Add a Topping instance to toppings.
        Raise TypeError("Must be a Topping instance") if not an instance of Topping.
        """
        # TODO: Implement add_topping
        if not isinstance(topping, Topping):
            raise TypeError("Must be a Topping instance")
        self.toppings.append(topping)

    def get_price(self) -> float:
        """Calculate total price:
        base_price + crust.extra_cost + sum of all topping prices.
        """
        # TODO: Implement get_price
        toppings_cost = sum(t.price for t in self.toppings)
        return self.base_price + self.crust.extra_cost + toppings_cost

    def get_ingredients_summary(self) -> str:
        """Return a string listing crust, sauce, and toppings.
        Format: 'Crust: {crust.name}, Sauce: {sauce.name}, Toppings: {toppings or 'None'}'
        """
        # TODO: Implement get_ingredients_summary
        if not self.toppings:
            return f"Crust: {self.crust.name}, Sauce: {self.sauce.name}, Toppings: None"
        return f"Crust: {self.crust.name}, Sauce: {self.sauce.name}, Toppings: {', '.join(t.name for t in self.toppings)}"


#######
# USAGE
#######

# from exercise import Crust, Sauce, Topping, Pizza
# myPizza = Pizza(
#     "Chicken-Pizza",
#     2.0,
#     Crust("thin"),
#     Sauce("Chilli", True),
# )

# myPizza.get_ingredients_summary()
#             # Output: 'Crust: thin, Sauce: Chilli, Toppings: None'

# myPizza.add_topping(Topping("Olives"))
# myPizza.add_topping(Topping("Mushrooms", 2.0))
# myPizza.add_topping(Topping("Extra-Chicken", 1.8))
# myPizza.get_ingredients_summary()
#      # Output: 'Crust: thin, Sauce: Chilli, Toppings: Olives, Mushrooms, Extra-Chicken'
# myPizza.get_price()
#     # Output: 7.3, bcoz 2.0 + 1.5 + 2.0 + 1.8 = 7.3

# myBeverage = Beverage("Cola-Sprite", 1.75, 12)
# myBeverage.get_price()
#     # Output: 1.75

# Pizza_Price = myPizza.get_price()
# Beverage_Price = myBeverage.get_price()
# Total_Price = Pizza_Price + Beverage_Price
# print(f"Total Price: {Total_Price:.2f}")
#     # Output -> Total Price: 9.05
