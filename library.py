class Library:
    """Клас бібліотеки"""

    def __init__(self):
        self.books = []
        self.users = []
        self.loans = []

    def add_book(self, title, author, isbn):
        # Дублювання коду та магічні числа
        if len(title) < 3:
            return False
        if len(author) < 2:
            return False
        if len(isbn) != 13:
            return False

        book = {"title": title, "author": author, "isbn": isbn, "available": True}
        self.books.append(book)
        return True

    def add_user(self, name, email):
        # Магічне число та дублювання логіки валідації
        if len(name) < 3:
            return False
        if "@" not in email:
            return False

        user = {"name": name, "email": email, "id": len(self.users) + 1}
        self.users.append(user)
        return True

    def borrow_book(self, user_id, isbn):
        # Висока цикломатична складність та магічні числа
        if user_id <= 0:
            return "Invalid user"

        user = None
        for u in self.users:
            if u["id"] == user_id:
                user = u
                break
        if user is None:
            return "User not found"

        book = None
        for b in self.books:
            if b["isbn"] == isbn:
                book = b
                break
        if book is None:
            return "Book not found"

        if not book["available"]:
            return "Book not available"

        # Перевірка ліміту позик (магічне число 3)
        user_loans = 0
        for loan in self.loans:
            if loan["user_id"] == user_id and loan["returned"] == False:
                user_loans += 1

        if user_loans >= 3:
            return "Loan limit reached"

        book["available"] = False
        loan = {"user_id": user_id, "isbn": isbn, "returned": False}
        self.loans.append(loan)
        return "Book borrowed"

    def return_book(self, user_id, isbn):
        for loan in self.loans:
            if loan["user_id"] == user_id and loan["isbn"] == isbn:
                if not loan["returned"]:
                    loan["returned"] = True
                    for book in self.books:
                        if book["isbn"] == isbn:
                            book["available"] = True
                            return True
        return False

    def get_statistics(self):
        # God Object: метод розраховує забагато показників одночасно
        total_books = len(self.books)
        total_users = len(self.users)
        available = 0
        for book in self.books:
            if book["available"]:
                available += 1

        borrowed = total_books - available
        active_loans = 0
        for loan in self.loans:
            if not loan["returned"]:
                active_loans += 1

        return {
            "total books": total_books,
            "total users": total_users,
            "available books": available,
            "borrowed books": borrowed,
            "active loans": active_loans
        }

    def search_books(self, query):
        results = []
        if len(query) < 2:  # Магічне число
            return results
        for book in self.books:
            if query.lower() in book["title"].lower() or query.lower() in book["author"].lower():
                results.append(book)
        return results

    def get_user_loans(self, user_id):
        loans = []
        for loan in self.loans:
            if loan["user_id"] == user_id and not loan["returned"]:
                loans.append(loan)
        return loans