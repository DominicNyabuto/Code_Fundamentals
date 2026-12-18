"""Milestone 06 Exercise: Pythonic Dunder Methods in Berry's Pizza.

Implement:
1. Pizza: __repr__, __str__, __eq__
2. PizzeriaOrder: __len__, __getitem__, __iter__, __add__, __repr__
"""

from typing import List, Any

class Pizza:
    def __init__(self, name: str, size: str, price: float):
        self.name = name
        self.size = size.lower()
        self.price = float(price)

    def __repr__(self) -> str:
        """Return: Pizza(name='{self.name}', size='{self.size}', price={self.price})"""
        return f"Pizza(name='{self.name}', size='{self.size}', price={self.price})"

    def __str__(self) -> str:
        """Return user-friendly: '{self.size.title()} {self.name} (${self.price:.2f})'"""
        return f"{self.size.title()} {self.name} (${self.price:.2f})"

    def __eq__(self, other: Any) -> bool:
        """Return True if other is a Pizza and has matching name, size, and price."""
        if not isinstance(other, Pizza):
            return False
        return self.name == other.name and self.size == other.size and self.price == other.price


class PizzeriaOrder:
    def __init__(self, customer_name: str, items: List[Pizza] = None):
        self.customer_name = customer_name
        self.items: List[Pizza] = list(items) if items else []

    def add_item(self, pizza: Pizza) -> None:
        self.items.append(pizza)

    def __len__(self) -> int:
        """Returns the number of pizzas in this order."""
        return len(self.items)

    def __getitem__(self, index: int) -> Pizza:
        """Allows indexing into items, e.g. order[0]."""
        return self.items[index]

    def __iter__(self):
        """Allows iterating through pizzas, e.g. for pizza in order:"""
        return iter(self.items)

    def __add__(self, other: "PizzeriaOrder") -> "PizzeriaOrder":
        """Merge this order and another order.
        Customer name becomes '{self.customer_name} & {other.customer_name}'.
        Items is the combined list of both orders' items.
        If other is not a PizzeriaOrder, raise TypeError.
        """
        if not isinstance(other, PizzeriaOrder):
            raise TypeError("Can only add another PizzeriaOrder")
        return PizzeriaOrder(
            f"{self.customer_name} & {other.customer_name}",
            self.items + other.items,
        )

    def __repr__(self) -> str:
        return f"PizzeriaOrder(customer='{self.customer_name}', items_count={len(self)})"

