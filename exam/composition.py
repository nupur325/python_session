# class Engine:
#     def start(self):
#         print("Engine started")

# class Car:
#     def __init__(self):
#         self.engine = Engine()

#     def start_car(self):
#         self.engine.start()
#         print("Car started")

# car = Car()
# car.start_car()

class Book:
    def __init__(self,title):
        self.title = title

class Library:
    def __init__(self):
        self.books = []

    def add_book(self,book):
        self.books.append(book)

    def display_book(self):
        for book in self.books:
            print(book.title)

lib = Library()
b1 = Book("Java")
lib.add_book(Book("Python"))
lib.add_book(b1)
lib.display_book()