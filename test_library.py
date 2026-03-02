import pytest
from library import Library

class TestLibraryBooks:
    """Тести для роботи з книгами"""
    def test_add_book_valid(self):
        lib = Library()
        result = lib.add_book("Python Programming", "John Doe", "1234567890123")
        assert result is True
        assert len(lib.books) == 1

    def test_add_book_short_title(self):
        lib = Library()
        result = lib.add_book("AB", "John Doe", "1234567890123")
        assert result is False

    def test_add_book_invalid_isbn(self):
        lib = Library()
        result = lib.add_book("Python Programming", "John Doe", "123")
        assert result is False

    def test_search_books_by_title(self):
        lib = Library()
        lib.add_book("Python Programming", "John Doe", "1234567890123")
        lib.add_book("Java Basics", "Jane Smith", "1234567890124")
        results = lib.search_books("Python")
        assert len(results) == 1
        assert results[0]["title"] == "Python Programming"

    def test_search_books_short_query(self):
        lib = Library()
        lib.add_book("Python Programming", "John Doe", "1234567890123")
        results = lib.search_books("P")
        assert len(results) == 0

class TestLibraryUsers:
    """Тести для роботи з користувачами"""
    def test_add_user_valid(self):
        lib = Library()
        result = lib.add_user("Alice Johnson", "alice@example.com")
        assert result is True
        assert len(lib.users) == 1

    def test_add_user_short_name(self):
        lib = Library()
        result = lib.add_user("Al", "al@example.com")
        assert result is False

    def test_add_user_invalid_email(self):
        lib = Library()
        result = lib.add_user("Alice", "invalid-email")
        assert result is False

class TestLibraryLoans:
    """Тести для позик книг"""
    def test_borrow_book_success(self):
        lib = Library()
        lib.add_book("Python Programming", "John Doe", "1234567890123")
        lib.add_user("Alice", "alice@example.com")
        result = lib.borrow_book(1, "1234567890123")
        assert result == "Book borrowed"
        assert lib.books[0]["available"] is False

    def test_borrow_book_user_not_found(self):
        lib = Library()
        lib.add_book("Python Programming", "John Doe", "1234567890123")
        result = lib.borrow_book(999, "1234567890123")
        assert result == "User not found"

    def test_borrow_book_not_found(self):
        lib = Library()
        lib.add_user("Alice", "alice@example.com")
        result = lib.borrow_book(1, "9999999999999")
        assert result == "Book not found"

    def test_return_book_success(self):
        lib = Library()
        lib.add_book("Python Programming", "John Doe", "1234567890123")
        lib.add_user("Alice", "alice@example.com")
        lib.borrow_book(1, "1234567890123")
        result = lib.return_book(1, "1234567890123")
        assert result is True
        assert lib.books[0]["available"] is True

class TestLibraryStatistics:
    """Тести статистики"""
    def test_get_statistics_empty(self):
        lib = Library()
        stats = lib.get_statistics()
        assert stats["total books"] == 0
        assert stats["total users"] == 0
        assert stats["available_books"] == 0

    def test_get_statistics_with_data(self):
        lib = Library()
        lib.add_book("Python Programming", "John Doe", "1234567890123")
        lib.add_book("Java Basics", "Jane Smith", "1234567890124")
        lib.add_user("Alice", "alice@example.com")
        lib.borrow_book(1, "1234567890123")
        stats = lib.get_statistics()
        assert stats["total books"] == 2
        assert stats["total users"] == 1
        assert stats["borrowed books"] == 1

    def test_get_user_loans(self):
        lib = Library()
        lib.add_book("Python Programming", "John Doe", "1234567890123")
        lib.add_user("Alice", "alice@example.com")
        lib.borrow_book(1, "1234567890123")
        loans = lib.get_user_loans(1)
        assert len(loans) == 1
        assert loans[0]["isbn"] == "1234567890123"