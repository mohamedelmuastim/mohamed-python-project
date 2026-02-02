from library_manager import LibraryManager

def start_menu():
    manager = LibraryManager()

    while True:
        print("\n1. View Books")
        print("2. Add Book (Librarian)")
        print("3. Borrow Book (Member)")
        print("4. Return Book (Member)")
        print("5. Exit")

        choice = input("Choose: ")

        if choice == "1":
            manager.show_books()
        elif choice == "2":
            book_id = input("Book ID: ")
            title = input("Title: ")
            manager.add_book(book_id, title)
        elif choice == "3":
            book_id = input("Book ID: ")
            manager.borrow_book(book_id)
        elif choice == "4":
            book_id = input("Book ID: ")
            manager.return_book(book_id)
        elif choice == "5":
            break
