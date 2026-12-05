class Pizza:
    SIZE_PRICES = {"small": 8.0, "medium": 10.0, "large": 12.0}
    TOPPING_PRICE = 1.50

    def __init__(self, size: str, crust: str):
        size = size.lower()
        if size not in self.SIZE_PRICES:
            raise ValueError(
                "Invalid pizza size. Must be 'small', 'medium', or 'large'"
            )
        self.size = size
        self.crust = crust.lower()
        self.toppings: list[str] = []

    def add_topping(self, topping: str) -> None:
        # -> None - The method does an action and returns nothing.
        """Add a lower-case topping string to self.toppings."""

        self.toppings.append(topping.lower())

    def calculate_price(self) -> float:
        """Calculate total price:
        base size price + (number of toppings * TOPPING_PRICE).
        """

        base_size_price = self.SIZE_PRICES[self.size]
        toppings_price = len(self.toppings) * self.TOPPING_PRICE
        return base_size_price + toppings_price

    def get_description(self) -> str:
        """Return formatted description string.
        Format:
        '{size} pizza with {crust} crust topped with:
                {comma separated toppings or 'Cheese Only'}'
        Example:
                'large pizza with thin crust topped with: mushrooms, olives'
        Example (no toppings):
                'small pizza with stuffed crust topped with: Cheese Only'
        """

        toppings_list = ", ".join(self.toppings) if self.toppings else "No Toppings"
        return f"{self.size} pizza with {self.crust} crust topped with: {toppings_list}"
