# inheritance

class Animal:
    def __init__(self, name):
        self.name = name
        self.is_alive = True

    def eat(self):
        print(f"{self.name} is eating")

    def sleep(self):
        print(f"{self.name} is sleeping")


class Dog(Animal):
    pass


class Cat(Animal):
    pass


class Mouse(Animal):
    pass


dog = Dog("Scooby")

cat = Cat("Meoww")

Mse = Mouse("xhi chi")

print(dog.name)
print(dog.is_alive)
print(dog.eat())
print(cat.name)
print(cat.is_alive)
print(cat.sleep())
print(Mse.name)
print(Mse.is_alive)
