"""Milestone 04 Exercise: Polymorphism & Duck Typing in Berry's Pizza.

Instructions:
1. Implement classes with polymorphic interfaces:
   - PizzaItem
   - BeverageItem
   - SideItem
   - DeliveryFeeItem (Duck typing example: not a food item, but quacks like a billable item!)
2. Implement Cart that calculates totals and renders receipts without type checks.
"""

from typing import List

class PizzaItem:
    def __init__(self, name: str, size: str, base_price: float, toppings_count: int):
        self.name = name
        self.size = size
        self.base_price = float(base_price)
        self.toppings_count = toppings_count

    def get_total_price(self) -> float:
        """Returns base_price + (toppings_count * 1.50)."""
        return self.base_price + (self.toppings_count * 1.50)

    def get_receipt_line(self) -> str:
        """Returns: '{size} {name} (w/ {toppings_count} toppings): ${price:.2f}'
        e.g. 'Large Margherita (w/ 2 toppings): $15.00'
        """
        price = self.get_total_price()
        return f"{self.size} {self.name} (w/ {self.toppings_count} toppings): ${price:.2f}"


class BeverageItem:
    def __init__(self, name: str, unit_price: float, quantity: int = 1):
        self.name = name
        self.unit_price = float(unit_price)
        self.quantity = quantity

    def get_total_price(self) -> float:
        """Returns unit_price * quantity."""
        return self.unit_price * self.quantity

    def get_receipt_line(self) -> str:
        """Returns: '{quantity}x {name}: ${total:.2f}'
        e.g. '2x Cold Brew: $6.00'
        """
        total = self.get_total_price()
        return f"{self.quantity}x {self.name}: ${total:.2f}"


class SideItem:
    def __init__(self, name: str, price: float, dip_sauce: str = "Garlic Mayo"):
        self.name = name
        self.price = float(price)
        self.dip_sauce = dip_sauce

    def get_total_price(self) -> float:
        """Returns self.price."""
        return self.price

    def get_receipt_line(self) -> str:
        """Returns: '{name} with {dip_sauce}: ${price:.2f}'
        e.g. 'Garlic Knots with Garlic Mayo: $5.00'
        """
        return f"{self.name} with {self.dip_sauce}: ${self.price:.2f}"


class DeliveryFeeItem:
    """Pure Duck Typing: This is a service fee, NOT a food menu item,
    yet it implements the identical interface!
    """
    def __init__(self, distance_miles: float, rate_per_mile: float = 1.25):
        self.distance_miles = float(distance_miles)
        self.rate_per_mile = float(rate_per_mile)

    def get_total_price(self) -> float:
        """Returns distance_miles * rate_per_mile."""
        return self.distance_miles * self.rate_per_mile

    def get_receipt_line(self) -> str:
        """Returns: 'Delivery Fee ({distance_miles:.1f} miles): ${price:.2f}'"""
        price = self.get_total_price()
        return f"Delivery Fee ({self.distance_miles:.1f} miles): ${price:.2f}"


class Cart:
    """Polymorphic Shopping Cart. It has NO idea what concrete classes are inside;
    it only trusts that every item responds to .get_total_price() and .get_receipt_line().
    """
    def __init__(self):
        self.items = []

    def add_item(self, item) -> None:
        """Add any item that has get_total_price and get_receipt_line methods.
        If it doesn't have both callable attributes, raise TypeError("Item must be billable").
        """
        if not callable(getattr(item, "get_total_price", None)):
            raise TypeError("Item must be billable")
        if not callable(getattr(item, "get_receipt_line", None)):
            raise TypeError("Item must be billable")
        self.items.append(item)

    def calculate_total(self) -> float:
        """Polymorphic sum of all items in cart."""
        return sum(item.get_total_price() for item in self.items)

    def generate_receipt(self) -> str:
        """Generate formatted multi-line receipt:
        Each line from item.get_receipt_line()
        Followed by '---'
        Followed by 'TOTAL: ${total:.2f}'
        """
        lines = [item.get_receipt_line() for item in self.items]
        lines.append("---")
        lines.append(f"TOTAL: ${self.calculate_total():.2f}")
        return "\n".join(lines)

