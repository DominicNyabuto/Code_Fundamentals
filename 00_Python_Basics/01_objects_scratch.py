temperature = 98.6
original = temperature
print(temperature)
print(original)

class Temp_Calc:
    temperature = 98.6
    def __init__(self, temperature) -> None:
        self.temperature = temperature

    def add(self, temperature: float, value:float) -> float:
        if value<=0:
            raise ValueError("Value can't be negative")
        return temperature += value

    def subtract(self, temperature:float, value:float) -> float:
        return temperature -= value
    def name(self,temperature, value):
        return temperature =+ value
