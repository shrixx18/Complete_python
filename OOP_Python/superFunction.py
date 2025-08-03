'''super() = Function used in a child class to call methods from a parent class
                allows you to extend the functionality of the inherited methods'''


class Shape:
    def __init__(self, color, filled):
        self.color = color
        self.filled = filled


class Circle(Shape):
    def __init__(self, color, filled, radius):
        super().__init__(color, filled)
        self.radius = radius


class Sqr(Shape):
    def __init__(self, color, filled, width):
        super().__init__(color, filled)
        self.width = width


class Tri(Shape):
    def __init__(self, color, filled, width, height):
        super().__init__(color, filled)
        self.width = width
        self.height = height


crc = Circle(color="red", filled=True, radius=5)

sqr = Sqr("blue", False, 6)

print(crc.color)
print(crc.filled)
print(f"{crc.radius} cms")

print(sqr.color)
print(sqr.filled)
print(sqr.width)
