# Name : Tabassum Bano
# ERP-Id : RU-25-11512
# Unit : 03
# Question : 03



# Que : OOP Library Management Capstone Full OOP Application: Composition, Class/Static Methods


class Book:

    def __init__(self, title, author, isbn):
        self.title = title
        self.author = author
        self.isbn = isbn
        self.available = True

    @staticmethod
    def validate(isbn):
        return isbn.isdigit() and len(isbn) == 13


class Member:

    def __init__(self, name, member_id):
        self.name = name
        self.member_id = member_id
        self.borrowed = []
        self.fine = 0


class Library:

    loan_days = 14
    books = []
    members = []
    history = []

    @classmethod
    def update_loan_days(cls, days):
        cls.loan_days = days

    def add_book(self, book):
        self.books.append(book)
        print("Book Added")

    def add_member(self, member):
        self.members.append(member)
        print("Member Added")

    def issue_book(self, isbn, member_id):

        book = None
        member = None

        for b in self.books:
            if b.isbn == isbn:
                book = b

        for m in self.members:
            if m.member_id == member_id:
                member = m

        if book != None and member != None:

            if book.available and len(member.borrowed) < 3:

                book.available = False
                member.borrowed.append(book)

                self.history.append("Book Issued: " + book.title)

                print("Book Issued Successfully")

            else:
                print("Book Not Available or Limit Reached")

        else:
            print("Book or Member Not Found")

    def return_book(self, isbn, member_id):

        for m in self.members:

            if m.member_id == member_id:

                for b in m.borrowed:

                    if b.isbn == isbn:

                        b.available = True
                        m.borrowed.remove(b)

                        days = int(input("Enter late days: "))

                        if days > 0:
                            fine = days * 5
                            m.fine += fine
                            print("Fine:", fine)

                        self.history.append("Book Returned: " + b.title)

                        print("Book Returned")
                        return

        print("Record Not Found")

    def search_book(self, title):

        for b in self.books:
            if title.lower() in b.title.lower():
                print(b.title, b.author, b.isbn)


library = Library()

while True:

    print("\n===== LIBRARY MENU =====")
    print("1. Add Book")
    print("2. Add Member")
    print("3. Issue Book")
    print("4. Return Book")
    print("5. Search Book")
    print("6. Update Loan Days")
    print("7. Show History")
    print("8. Exit")

    ch = int(input("Enter choice: "))

    if ch == 1:

        title = input("Enter title: ")
        author = input("Enter author: ")
        isbn = input("Enter 13 digit ISBN: ")

        if Book.validate(isbn):
            book = Book(title, author, isbn)
            library.add_book(book)
        else:
            print("Invalid ISBN")

    elif ch == 2:

        name = input("Enter member name: ")
        mid = input("Enter member ID: ")

        member = Member(name, mid)
        library.add_member(member)

    elif ch == 3:

        isbn = input("Enter ISBN: ")
        mid = input("Enter member ID: ")

        library.issue_book(isbn, mid)

    elif ch == 4:

        isbn = input("Enter ISBN: ")
        mid = input("Enter member ID: ")

        library.return_book(isbn, mid)

    elif ch == 5:

        title = input("Enter book title: ")
        library.search_book(title)

    elif ch == 6:

        days = int(input("Enter loan days: "))
        Library.update_loan_days(days)

    elif ch == 7:

        print(library.history)

    elif ch == 8:
        break

    else:
        print("Invalid Choice")
