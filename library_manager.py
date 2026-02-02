from book import Book
from json_storage import JsonStorage

class LibraryManager:
    def __init__(self):
        self.storage = JsonStorage()
        self.data = self.storage.load()
        self.books = [Book(b["id"], b["title"]) for b in self.data["books"]]

    def save_books(self):
        self.data["books"] = [{"id": b._Book__book_id, "title": b._Book__title} for b in self.books]
        self.storage.save(self.data)

    def add_book(self, book_id, title):
        self.books.append(Book(book_id, title))
        self.save_books()

    def show_books(self):
        for book in self.books:
            print(book.get_info())

    def borrow_book(self, book_id):
        for book in self.books:
            if book._Book__book_id == book_id and book.is_available():
                book.borrow()
                print("Book borrowed successfully.")
                return
        print("Book not available.")

    def return_book(self, book_id):
        for book in self.books:
            if book._Book__book_id == book_id:
                book.return_book()
                print("Book returned.")
                return
        print("Book not found.")
