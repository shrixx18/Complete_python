#   abstarct class :
#   A class that cannot be instantiated on its own ; meant to be subclassed
#   they can contain abstract methods, which are declared but have no implementation
#   abstract class benefits :
#               1. Prevents instantiation of the class itself
#               2. requires children to use inherited abstract methods

from abc import ABC, abstractmethod


class Vehicle(ABC):
    @abstractmethod
    def go(self):
        pass

    @abstractmethod
    def stop(self):
        pass


class Car(Vehicle):
    def __init__(self, name):
        self.name = name

    def go(self):
        print(f"You drive the {self.name}")

    def stop(self):
        print(f"You stop the {self.name}")


veh = Car("Bacardi")
veh.go()
veh.stop()


class MoTc(Vehicle):
    def __init__(self, name):
        self.name = name

    def go(self):
        print(f"You ride the {self.name}")

    def stop(self):
        print(f"You stop the {self.name}")


class Boat(Vehicle):
    def __init__(self, name):
        self.name = name

    def go(self):
        print(f"You breeze the {self.name}")

    def stop(self):
        print(f"You beached the {self.name}")


b = Boat("Martini")
b.go()
b.stop()
