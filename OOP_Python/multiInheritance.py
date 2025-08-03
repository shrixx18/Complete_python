class Animal:
    def __init__(self, name):
        self.name = name

    def eat(self):
        print(f"{self.name} is eating")

    def sleep(self):
        print(f"{self.name} is sleeping")


class Prey(Animal):
    def flee(self):
        print(f"{self.name} is fleeing")


class Pred(Animal):
    def hunt(self):
        print(f"{self.name} is hunting")


class Rabbit(Prey):
    pass


class Hawk(Pred):
    pass


class Fish(Prey, Pred):
    pass


# rab = Rabbit()
# hk = Hawk()
# fish = Fish()

# rab.flee()
# hk.hunt()
# fish.flee()
# fish.hunt()
rabbit = Rabbit("Dendu")
hawk = Hawk("Stark")
fish = Fish("Golden")

rabbit.sleep()
rabbit.eat()

fish.eat()
