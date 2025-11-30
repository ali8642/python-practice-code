class Library:
    def __init__(self):
        self.noBooks = 0
        self.books = []

    def addBook(self, book):
        self.books.append(book)
        self.noBooks = len(self.books)

    def showinfo(self):
        print(f"The library has {self.noBooks} books. The books are:")
        for book in self.books:
            print(book)
    while True:
        def set_books(addBook):
            return addBook.aapend(input("Book name: "))

l1 = Library()
l1.addBook("Twisted Lies")
l1.showinfo()