class Temp_Calc:
    def __init__(self, temperature: float) -> None:
        self.temperature = temperature

    def add(self, value: float) -> float:
        self.temperature += value
        return self.temperature

    def subtract(self, value: float) -> float:
        self.temperature -= value
        return self.temperature

    def description(self) -> str:
        return f"The current temperature is {self.temperature:.2f} degrees."


def main() -> None:
    starting_temperature = float(input("Enter the starting temperature: "))
    calculator = Temp_Calc(starting_temperature)
    print(calculator.description())

    amount_to_add = float(input("Enter a value to add: "))
    calculator.add(amount_to_add)
    print(calculator.description())

    amount_to_subtract = float(input("Enter a value to subtract: "))
    calculator.subtract(amount_to_subtract)
    print(calculator.description())


if __name__ == "__main__":
    main()
