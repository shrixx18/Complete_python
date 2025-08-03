# Magic medthods : __init__, __str__, __eq__
#                   Dunder methods, they are automatically called by many of Python's built-in
#                   operations. They allow developers to define or cutomize the behaviour of objects

class Book:
    def __init__(self, title, auth, num_pages):
        self.title = title
        self.auth = auth
        self.num_pages = num_pages

    def __str__(self):
        return f"'{self.title}' by {self.auth}"

    def __eq__(self, other):
        return self.title == other.title and self.auth == other.auth

    def __lt__(self, other):
        return self.num_pages < other.num_pages

    def __gt__(self, other):
        return self.num_pages > other.num_pages


b1 = Book("The honky tits Story", "Mir Waiz", 100)
b2 = Book("The beach booty", "Bikini Islands", 109)
b3 = Book("The beach booty", "Bikini Islands", 100)

print(b1)  # instead of adress of objects we will now receive the contents thanks to __str__
print(b2)
print(b3 == b2)
print(b1 > b2)
