"""
test_library.py
Unit tests for the Library Management System.
Run with: python -m unittest test_library -v
      or: python -m pytest test_library.py -v  (if pytest is installed)
"""

import sys, os, unittest
sys.path.insert(0, os.path.dirname(__file__))

from book import Book
from member import RegularMember, PremiumMember
from library import Library


class TestBook(unittest.TestCase):

    def test_book_creation(self):
        book = Book("B001", "Clean Code", "Robert Martin", "Programming", 3)
        self.assertEqual(book.book_id, "B001")
        self.assertEqual(book.total_copies, 3)
        self.assertEqual(book.available_copies, 3)

    def test_book_is_available(self):
        book = Book("B001", "Clean Code", "shyam", "Programming", 2)
        self.assertTrue(book.is_available())

    def test_book_borrow_reduces_copies(self):
        book = Book("B001", "Clean Code", "shyam", "Programming", 2)
        book.borrow()
        self.assertEqual(book.available_copies, 1)

    def test_book_borrow_fails_when_no_copies(self):
        book = Book("B001", "Clean Code", "shyam", "Programming", 1)
        book.borrow()
        result = book.borrow()
        self.assertFalse(result)

    def test_book_return_increases_copies(self):
        book = Book("B001", "Clean Code", "shyam", "Programming", 2)
        book.borrow()
        book.return_book()
        self.assertEqual(book.available_copies, 2)

    def test_book_return_fails_when_all_present(self):
        book = Book("B001", "Clean Code", "shyam" , "Programming", 2)
        result = book.return_book()
        self.assertFalse(result)


class TestMember(unittest.TestCase):

    def test_regular_borrow_limit(self):
        m = RegularMember("M001", "", "alice@mail.com")
        self.assertEqual(m.MAX_BORROW_LIMIT, 3)

    def test_premium_borrow_limit(self):
        m = PremiumMember("M002", "Bob", "bob@mail.com")
        self.assertEqual(m.MAX_BORROW_LIMIT, 7)

    def test_can_borrow(self):
        m = RegularMember("M001", "Alice", "alice@mail.com")
        self.assertTrue(m.can_borrow())

    def test_borrow_limit_reached(self):
        m = RegularMember("M001", "Alice", "alice@mail.com")
        m.borrow_book("B001"); m.borrow_book("B002"); m.borrow_book("B003")
        self.assertFalse(m.can_borrow())

    def test_return_book(self):
        m = RegularMember("M001", "Alice", "alice@mail.com")
        m.borrow_book("B001")
        self.assertTrue(m.return_book("B001"))
        self.assertNotIn("B001", m.get_borrowed_books())

    def test_return_unborrowed(self):
        m = RegularMember("M001", "Alice", "alice@mail.com")
        self.assertFalse(m.return_book("B999"))

    def test_polymorphism(self):
        self.assertEqual(RegularMember("M001","A","a@b.com").get_member_type(), "Regular")
        self.assertEqual(PremiumMember("M002","B","b@b.com").get_member_type(), "Premium")


class TestLibrary(unittest.TestCase):

    def setUp(self):
        self.lib = Library("Test Library")
        self.lib.add_book(Book("B001", "Clean Code", "Robert Martin", "Programming", 2))
        self.lib.add_book(Book("B002", "Sapiens", "Harari", "History", 1))
        self.lib.register_member(RegularMember("M001", "Alice", "alice@mail.com"))
        self.lib.register_member(PremiumMember("M002", "Bob", "bob@mail.com"))

    def test_borrow_success(self):
        self.assertTrue(self.lib.borrow_book("M001", "B001"))

    def test_borrow_invalid_member(self):
        self.assertFalse(self.lib.borrow_book("M999", "B001"))

    def test_borrow_invalid_book(self):
        self.assertFalse(self.lib.borrow_book("M001", "B999"))

    def test_borrow_unavailable_book(self):
        self.lib.borrow_book("M001", "B002")
        self.assertFalse(self.lib.borrow_book("M002", "B002"))

    def test_borrow_limit_enforced(self):
        self.lib.add_book(Book("B003","Book3","A","G",2))
        self.lib.add_book(Book("B004","Book4","A","G",2))
        self.lib.borrow_book("M001","B001"); self.lib.borrow_book("M001","B002")
        self.lib.borrow_book("M001","B003")
        self.assertFalse(self.lib.borrow_book("M001","B004"))

    def test_return_success(self):
        self.lib.borrow_book("M001","B001")
        self.assertTrue(self.lib.return_book("M001","B001"))

    def test_return_not_borrowed(self):
        self.assertFalse(self.lib.return_book("M001","B001"))

    def test_search_by_genre(self):
        results = self.lib.search_by_genre("programming")
        self.assertEqual(len(results), 1)
        self.assertEqual(results[0].book_id, "B001")

    def test_search_by_author(self):
        results = self.lib.search_by_author("harari")
        self.assertEqual(len(results), 1)

    def test_search_no_results(self):
        self.assertEqual(self.lib.search_by_title("nonexistent"), [])


if __name__ == "__main__":
    unittest.main()
