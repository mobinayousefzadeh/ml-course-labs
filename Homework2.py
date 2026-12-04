
# ------------------------------------------
# Book Class
# ------------------------------------------
import json


class Book:
    def __init__(self, title: str, author: str, year: int) -> None:
        self.title = title
        self.author = author
        self.year = year
        self.available = True

    def borrow(self) -> bool:
        if self.available:
            self.available = False
            return True
        else:
            return False

    def return_book(self) -> None:
        if not self.available:
            self.available = True
        

    def display(self) -> None:
        availability = "Available" if self.available else "Not available"
        print(f"{self.title} by {self.author} ({self.year}) - {availability}")


# ------------------------------------------
# User Class
# ------------------------------------------
class User:
    def __init__(self, name: str) -> None:
        self.name = name
        self.borrowed_books: list[Book] = []

    def borrow_book(self, book: Book) -> bool:
        self.borrowed_books.append(book)

    def return_book(self, book: Book) -> None:
        if book in self.borrowed_books:
            self.borrowed_books.remove(book)
            book.return_book()

    def display(self) -> None:
        borrowed_titles = [book.title for book in self.borrowed_books]
        borrowed_str = ", ".join(borrowed_titles) if borrowed_titles else "No books borrowed"
        print(f"User: {self.name}, Borrowed Books: {borrowed_str}")


# ------------------------------------------
# Library Class
# ------------------------------------------
class Library:
    def __init__(self) -> None:
        self.books: list[Book] = []
        self.users: list[User] = []

    # ---------- Book Management ----------

    def add_book(self, book: Book) -> None:
        self.books.append(book)

    def remove_book(self, title: str) -> None:
        self.books = [book for book in self.books if book.title != title]

    def search_book(self, title: str) -> Book | None:
        for book in self.books:
            if book.title == title:
                return book
        return None

    def show_all_books(self) -> None:
        for book in self.books:
            book.display()

    def show_available_books(self) -> None:
        for book in self.books:
            if book.available:
                book.display()

    # ---------- User Management ----------

    def add_user(self, user: User) -> None:
        self.users.append(user)

    def search_user(self, name: str) -> User | None:
        for user in self.users:
            if user.name == name:
                return user
        return None

    # ---------- Borrow / Return ----------

    def borrow_book(self, user_name: str, book_title: str) -> None:
        user = self.search_user(user_name)
        book = self.search_book(book_title)

        if user is None:
            print(f"User '{user_name}' not found.")
            return
        if book is None:
            print(f"Book '{book_title}' not found.")
            return
        if user.borrow_book(book):
            if book.borrow():
                print(f"Book '{book_title}' borrowed by '{user_name}'.")
            else:
                print(f"Book is already borrowed.")
    def return_book(self, user_name: str, book_title: str) -> None:
        user = self.search_user(user_name)
        book = self.search_book(book_title)

        if user is None:
            print(f"User '{user_name}' not found.")
            return
        if book is None:
            print(f"Book '{book_title}' not found.")
            return
        if book not in user.borrowed_books:
            print(f"User '{user_name}' did not borrow '{book_title}'.")
            return
        user.return_book(book)
        print(f"Book '{book_title}' returned by '{user_name}'.")

    # ---------- File Handling ----------

    def save_books(self, filename: str) -> None:
        data = []
        for book in self.books:
            data.append({
                "title": book.title,
                "author": book.author,
                "year": book.year,
                "available": book.available
            })
        with open(filename, "w", encoding="utf-8") as file:
            json.dump(data, file,ensure_ascii=False, indent=4)
        print(f"Books saved to {filename}.")
 
    def load_books(self, filename: str) -> None:
        with open(filename, "r", encoding="utf-8") as file:
            data = json.load(file)
            self.books = []
            for item in data:
                book = Book(item["title"], item["author"], item["year"])
                book.available = item["available"]
                self.books.append(book)
        print(f"Books loaded from {filename}.")


# ------------------------------------------
# User Interface
# ------------------------------------------
def print_menu():
    print("\n========== Library Management ==========")
    print("Available commands:")
    print("  add_book")
    print("  remove_book")
    print("  search_book")
    print("  show_all_books")
    print("  show_available_books")
    print("  add_user")
    print("  search_user")
    print("  borrow_book")
    print("  return_book")
    print("  save_books")
    print("  load_books")
    print("  exit")


def run(library):
    while True:
        print_menu()

        command = input("\nCommand: ").strip().lower()

        match command:

            case "add_book":
                title = input("Title: ")
                author = input("Author: ")
                year = int(input("Year: "))

                book = Book(title, author, year)
                library.add_book(book)

            case "remove_book":
                title = input("Title: ")
                library.remove_book(title)

            case "search_book":
                title = input("Title: ")
                result = library.search_book(title)

                if result:
                    result.display()
                else:
                    print("Book not found.")

            case "show_all_books":
                library.show_all_books()

            case "show_available_books":
                library.show_available_books()

            case "add_user":
                name = input("User name: ")

                user = User(name)
                library.add_user(user)

            case "search_user":
                name = input("User name: ")
                result = library.search_user(name)

                if result:
                    result.display()
                else:
                    print("User not found.")

            case "borrow_book":
                user_name = input("User name: ")
                book_title = input("Book title: ")

                library.borrow_book(user_name, book_title)

            case "return_book":
                user_name = input("User name: ")
                book_title = input("Book title: ")

                library.return_book(user_name, book_title)

            case "save_books":
                filename = input("File name: ")
                library.save_books(filename)

            case "load_books":
                filename = input("File name: ")
                library.load_books(filename)

            case "exit":
                print("Goodbye!")
                break

            case _:
                print("Unknown command.")


# ------------------------------------------
# Main
# ------------------------------------------
if __name__ == "__main__":

    # Create a library
    library = Library()

    # Create some books
    clean_code = Book("Clean Code", "Robert C. Martin", 2008)
    python_crash_course = Book("Python Crash Course", "Eric Matthes", 2023)

    # Create a user
    alice = User("Alice")

    # Add data to the library
    library.add_book(clean_code)
    library.add_book(python_crash_course)
    library.add_user(alice)

    # Example method calls
    library.show_all_books()
    library.search_book("Clean Code")

    # Start the application
    run(library)
