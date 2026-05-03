from abc import ABC, abstractmethod

# Encapsulation
class Book:
    def __init__(self, book_id, title, author):
        self.__book_id = book_id
        self.__title = title
        self.__author = author
        self.__issued = False

    def get_id(self):
        return self.__book_id

    def get_title(self):
        return self.__title

    def get_author(self):
        return self.__author

    def is_issued(self):
        return self.__issued

    def issue(self):
        self.__issued = True

    def return_book(self):
        self.__issued = False


#  Abstraction
class User(ABC):
    def __init__(self, name):
        self.name = name

    @abstractmethod
    def role(self):
        pass

# Inheritance + Polymorphism

class Student(User):
    def __init__(self, name, student_id):
        super().__init__(name)
        self.student_id = student_id

    def role(self):
        return "Student"


class Librarian(User):
    def role(self):
        return "Librarian"


#  Library System
class Library:
    books = []
    users = []

    @classmethod
    def add_book(cls, title, author):
        book_id = len(cls.books) + 101
        cls.books.append(Book(book_id, title, author))
        print("Book added successfully!")

    @classmethod
    def show_books(cls):
        if not cls.books:
            print("No books available")
            return

        for b in cls.books:
            status = "Issued" if b.is_issued() else "Available"
            print(f"ID:{b.get_id()}, Title:{b.get_title()}, Author:{b.get_author()}, Status:{status}")

    @classmethod
    def issue_book(cls, book_id):
        for b in cls.books:
            if b.get_id() == book_id and not b.is_issued():
                b.issue()
                print("Book issued successfully!")
                return
        print("Book not available")

    @classmethod
    def return_book(cls, book_id):
        for b in cls.books:
            if b.get_id() == book_id and b.is_issued():
                b.return_book()
                print("Book returned successfully!")
                return
        print("Invalid return")

    @classmethod
    def register_user(cls, name, role, student_id=None):
        if role == 'student':
            user = Student(name, student_id)
        else:
            user = Librarian(name)

        cls.users.append(user)
        print("User registered successfully!")

    @classmethod
    def welcome_or_register(cls, name, role, student_id=None):
        clean_name = name.strip()
        if not clean_name:
            print("Invalid name")
            return None

        if role == "student":
            clean_id = (student_id or "").strip()
            if not clean_id:
                print("Invalid id")
                return None

            for u in cls.users:
                if isinstance(u, Student) and u.student_id == clean_id:
                    if u.name != clean_name:
                        print("Invalid id")
                        return None
                    print(f"Welcome back, {u.name}!")
                    return u

            cls.register_user(clean_name, role, clean_id)
            return cls.users[-1]

        for u in cls.users:
            if u.name == clean_name:
                print(f"Welcome back, {u.name}!")
                return u

        cls.register_user(clean_name, role)
        return cls.users[-1]

    @classmethod
    def show_users(cls):
        if not cls.users:
            print("No users")
            return
        for u in cls.users:
            if isinstance(u, Student):
                print(f"Name: {u.name}, Role: {u.role()}, ID: {u.student_id}")
            else:
                print(f"Name: {u.name}, Role: {u.role()}")


def main():
    while True:
        print("\n------ LIBRARY SYSTEM ------")
        print("1. Librarian")
        print("2. Student")
        print("3. Exit")

        choice = input("Choose: ")

        # Librarian Panel
        if choice == "1":
            print("\n--- Librarian Panel ---")

            while True:
                print("\n1. Add Book")
                print("2. Show Books")
                print("3. Show Users")
                print("4. Back")

                op = input("Choose: ")

                if op == "1":
                    title = input("Book title: ")
                    author = input("Author: ")
                    Library.add_book(title, author)

                elif op == "2":
                    Library.show_books()

                elif op == "3":
                    Library.show_users()

                elif op == "4":
                    break

                else:
                    print("Invalid option")

        # Student Panel
        elif choice == "2":
            name = input("Enter your name: ")
            student_id = input("Enter your student id: ")
            user = Library.welcome_or_register(name, "student", student_id)
            if user is None:
                continue

            while True:
                print("\n--- Student Panel ---")
                print("1. View Books")
                print("2. Issue Book")
                print("3. Return Book")
                print("4. Back")

                op = input("Choose: ")

                if op == "1":
                    Library.show_books()

                elif op == "2":
                    book_id = int(input("Enter Book ID: "))
                    Library.issue_book(book_id)

                elif op == "3":
                    book_id = int(input("Enter Book ID: "))
                    Library.return_book(book_id)

                elif op == "4":
                    break

                else:
                    print("Invalid option")

        elif choice == "3":
            break

        else:
            print("Invalid choice")


if __name__ == "__main__":
    main()