class Book:
    def __init__(self, book_id, title):
        self.__book_id = book_id
        self.__title = title
        self.__available = True

    def is_available(self):
        return self.__available

    def borrow(self):
        self.__available = False

    def return_book(self):
        self.__available = True

    def get_info(self):
        status = "Available" if self.__available else "Borrowed"
        return f"{self.__book_id} - {self.__title} ({status})"
