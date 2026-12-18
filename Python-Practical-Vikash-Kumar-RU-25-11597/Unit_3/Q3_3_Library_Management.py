# Name: Vikash Kumar
# Roll Number / ERP: RU-25-11597
# Unit: 3
# Question Number: 3.3


from datetime import date, timedelta

class Book:
    def __init__(self, isbn, title, author):
        self.isbn, self.title, self.author = isbn, title, author
        self.available = True

    @staticmethod
    def valid_isbn(isbn):
        return isbn.isdigit() and len(isbn) in (10, 13)

class Member:
    def __init__(self, member_id, name):
        self.member_id, self.name = member_id, name
        self.borrowed_books = []
        self.fine_balance = 0.0

class Library:
    default_loan_days = 14

    def __init__(self):
        self.books = []
        self.members = []
        self.transactions = []

    @classmethod
    def set_loan_days(cls, days):
        if days > 0:
            cls.default_loan_days = days

    def add_book(self, book):
        if not Book.valid_isbn(book.isbn):
            print("Invalid ISBN. Use 10 or 13 digits.")
            return
        self.books.append(book)

    def issue_book(self, isbn, member):
        book = next((b for b in self.books if b.isbn == isbn), None)
        if book is None:
            print("Book not found.")
        elif not book.available:
            print("Book is currently unavailable.")
        elif len(member.borrowed_books) >= 3:
            print("Borrowing limit reached (maximum 3 books).")
        else:
            book.available = False
            due = date.today() + timedelta(days=self.default_loan_days)
            member.borrowed_books.append((book, due))
            self.transactions.append(f"{member.name} borrowed {book.title}")
            print("Book issued. Due date:", due)

    def return_book(self, isbn, member):
        for item in member.borrowed_books:
            book, due = item
            if book.isbn == isbn:
                days_late = max(0, (date.today() - due).days)
                fine = days_late * 5
                member.fine_balance += fine
                member.borrowed_books.remove(item)
                book.available = True
                self.transactions.append(f"{member.name} returned {book.title}")
                print(f"Book returned. Late fine: Rs. {fine}")
                return
        print("This member has not borrowed that book.")

    def search(self, text):
        found = [b for b in self.books
                 if text.lower() in b.title.lower()
                 or text.lower() in b.author.lower()]
        for book in found:
            print(book.title, "|", book.author,
                  "|", "Available" if book.available else "Issued")
        if not found:
            print("No matching books.")

library = Library()
library.add_book(Book("1234567890", "Python Basics", "John Smith"))
library.add_book(Book("1234567890123", "Data Structures", "A. Kumar"))
member = Member("M101", "Vikash Kumar")

while True:
    print("\n1 Search book  2 Issue book  3 Return book")
    print("4 Show member details  5 Show transaction log  0 Exit")
    choice = input("Choice: ")

    if choice == "1":
        library.search(input("Enter title or author: "))
    elif choice == "2":
        library.issue_book(input("Enter ISBN: "), member)
    elif choice == "3":
        library.return_book(input("Enter ISBN: "), member)
    elif choice == "4":
        print("Member:", member.name, "| Fine balance: Rs.", member.fine_balance)
        print("Borrowed:", [b.title for b, due in member.borrowed_books])
    elif choice == "5":
        print("\n".join(library.transactions) or "No transactions yet.")
    elif choice == "0":
        break
    else:
        print("Invalid choice.")
