class Engine:
    def __init__(self, horse_power):
        self.horse_power = horse_power


class Wheel:
    def __init__(self, wheel_size):
        self.wheel_size = wheel_size


class Car:
    def __init__(self, brand, model, horse_power, wheel_size):
        self.brand = brand
        self.model = model
        self.engine = Engine(horse_power)
        self.wheels = [Wheel(wheel_size) for wheel in range(4)]

    def display_car(self):
        return f"{self.brand} {self.model} with {self.engine.horse_power}(hp) and {self.wheels[0].wheel_size}(in) wheels"
