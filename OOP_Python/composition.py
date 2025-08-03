# composition = The composed object directly owns its components , which cannot exist
#               independently "owns -a " relationship
#

class Engine:
    def __init__(self, hp):
        self.hp = hp


class Wheel:
    def __init__(self, size):
        self.size = size


class Car:
    def __init__(self, make, model, hp, size):
        self.make = make
        self.model = model
        self.engine = Engine(hp)
        self.wheels = [Wheel(size) for wheel in range(4)]

    def display_car(self):
        return f"{self.make} {self.model} {self.engine.hp}HP {self.wheels[0].size} in"


c1 = Car(make="Ford", model="Mustang", hp=500, size=18)
print(c1.display_car())
