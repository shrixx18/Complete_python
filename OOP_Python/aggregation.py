# Aggregation = represents a relationship where one object (the whole)
#               contains references to one or more INDEPENDENT objects (the Parts)


class Library():
    def __init__(self, name):
        self.name = name
        self.books = []

    def add_book(self, book):
        self.books.append(book)

    def list_books(self):
        return [f"{book.title} by {book.author} " for book in self.books]


class Book:
    def __init__(self, title, author):
        self.title = title
        self.author = author


libr = Library("Honky Library")

book1 = Book("The Horny Days", "Mark Don")
book2 = Book("The normal Days", "Stephen Don")
book3 = Book("The silly Days", "Mark Clasoa")

libr.add_book(book1)
libr.add_book(book2)
libr.add_book(book3)

print(libr.name)

for book in libr.list_books():
    print(book)
