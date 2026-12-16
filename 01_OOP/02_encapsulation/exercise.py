"""Milestone 02 Exercise: Encapsulation & Data Protection in Berry's Pizza.

Implement:
1. `CashRegister`: Encapsulates cash balance with strict transaction controls.
2. `TrackedOrder`: Encapsulates status transitions so orders follow proper workflow.
"""


class InsufficientFundsError(Exception):
    """Raised when withdrawal exceeds available balance."""



class InvalidStateTransitionError(Exception):
    """Raised when an order status transition violates workflow rules."""



class CashRegister:
    """Encapsulates the pizzeria till. Nobody touches the drawer directly."""

    def __init__(self, initial_float: float = 100.0):
        """Initialize with private balance attribute `__balance`.
        If initial_float is negative, raise ValueError.
        """
        # TODO: Implement __init__
        if initial_float < 0:
            raise ValueError("Initial cash cannot be negative")
        self.__balance = float(initial_float)

    @property
    def balance(self) -> float:
        """Getter for current balance. Read-only attribute!"""
        # TODO: Implement balance getter

        return self.__balance

    # @balance.setter
    # def balance(self, new_balance) -> float:
    #     if new_balance < 0:
    #         raise ValueError("Balance cant be negative!")
    #     self.__balance = float(new_balance)
    #     return self.__balance

    # commented the Setter bcoz the test_milestone_02.py is checking for read-only property and raising AttributeError if we try to set the balance directly.

    # I only added the Setter for demonstration purpose only

    def deposit(self, amount: float) -> None:
        """Add positive cash amount to register.
        Raise ValueError("Deposit amount must be positive") if amount <= 0.
        """
        # TODO: Implement deposit
        if amount <= 0:
            raise ValueError("Deposit amount must be positive")
        self.__balance += amount

    def withdraw(self, amount: float) -> float:
        """Withdraw cash from register.
        Raise ValueError("Withdrawal amount must be positive") if amount <= 0.
        Raise InsufficientFundsError("Insufficient funds in register") if amount > self.balance.
        Return the withdrawn amount.
        """
        # TODO: Implement withdraw
        if amount <= 0:
            raise ValueError("Withdrawal amount must be positive")
        if amount > self.__balance:
            raise InsufficientFundsError("Insufficient funds in register")
        self.__balance -= amount
        return amount


class TrackedOrder:
    """An order that strictly enforces lifecycle states.
    Valid workflow progression:
    'DRAFT' -> 'CONFIRMED' -> 'PREPARING' -> 'OUT_FOR_DELIVERY' -> 'DELIVERED'
    'CANCELLED' can be reached only from 'DRAFT' or 'CONFIRMED'.
    """

    ALLOWED_STATES = [  # noqa: RUF012
        "DRAFT",
        "CONFIRMED",
        "PREPARING",
        "OUT_FOR_DELIVERY",
        "DELIVERED",
        "CANCELLED",
    ]

    VALID_TRANSITIONS = {  # noqa: RUF012
        "DRAFT": ["CONFIRMED", "CANCELLED"],
        "CONFIRMED": ["PREPARING", "CANCELLED"],
        "PREPARING": ["OUT_FOR_DELIVERY"],
        "OUT_FOR_DELIVERY": ["DELIVERED"],
        "DELIVERED": [],
        "CANCELLED": [],
    }

    def __init__(self, order_id: int):
        self._order_id = order_id
        self.__status = "DRAFT"

    @property
    def order_id(self) -> int:
        return self._order_id

    @property
    def status(self) -> str:
        """Read-only property returning current status."""
        # TODO: Implement status getter
        return self.__status

    def transition_to(self, new_status: str) -> None:
        """Change the order's status.
        new_status should be normalized to uppercase.
        If new_status is not a valid progression from current status,
        raise InvalidStateTransitionError(f"Cannot transition from {current} to {new_status}").
        """
        # TODO: Implement transition_to

        new_status = new_status.upper()
        allowed_next = self.VALID_TRANSITIONS.get(self.__status, [])

        if new_status not in allowed_next:
            raise InvalidStateTransitionError(
                f"Cannot transition from {self.__status} to {new_status}"
            )
        self.__status = new_status


########
# 1. Parent Class
# reg = CashRegister(288)
# reg.balance                # Output: 288.0 , using the Getter

# reg.balance = 898      # Uses the Setter to change balance to 898
# reg.balance          #Output: 898.0,Uses Getter for new balance

# reg.deposit(200)
# reg.balance                # Output: 488.0  # noqa: B018

# reg.withdraw(400)
# reg.balance                # Output: 88.0  # noqa: B018


# # 2. Child Class
# ord1Track = TrackedOrder(1)
# ord1Track.status                  # Output: 'DRAFT'  # noqa: B018

# ord1Track.transition_to("CONFIRMED")
# ord1Track.status                  # Output: 'CONFIRMED'  # noqa: B018
