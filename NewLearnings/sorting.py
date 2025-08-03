# lists

fruits = ["banana", "orange", "apple", "coconut"]
fruits.sort()
print(fruits)
fruits.sort(reverse=True)
print(fruits)


# tuples

fruits = ("banana", "orange", "apple", "coconut")
fruits = tuple(sorted(fruits))
print(fruits)
fruits = tuple(sorted(fruits, reverse=True))
print(fruits)


# dictionaries

fruits = {"banana": 105,
          "orange": 73,
          "apple": 27,
          "coconiut": 67}

fruits = dict(sorted(fruits.items()))
print(fruits)
fruits = dict(sorted(fruits.items(), key=lambda item: item[0], reverse=True))
print(fruits)


# objects

class Fruit:
    def __init__(self, name, cal):
        self.name = name
        self.cal = cal

    def __repr__(self):
        return f"{self.name} : {self.cal}"


fruits = [Fruit("banana", 105),
          Fruit("jhol", 90),
          Fruit("lassan", 89),
          Fruit("aam", 70)]

fruits = sorted(fruits, key=lambda fruit: fruit.name)
print(fruits)
fruits = sorted(fruits, key=lambda fruit: fruit.name, reverse=True)
print(fruits)
fruits = sorted(fruits, key=lambda fruit: fruit.cal, reverse=True)
print(fruits)
