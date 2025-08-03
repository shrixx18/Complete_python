class Dog:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def get_name(self):
        return self.name

    def get_age(self):
        return self.age


d = Dog("Tim", 12)
m = Dog("Bili", 13)
print(d.get_name())
print(d.get_age())
print(m.get_name())
print(m.get_age())
