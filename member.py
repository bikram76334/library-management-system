"""
member.py
Defines the Member base class and two subclasses: RegularMember and PremiumMember.
Demonstrates Inheritance and Polymorphism.
"""

from datetime import date


class Member:
    """
    Base class representing a library member.
    Demonstrates: Abstraction and Encapsulation.
    """

    MAX_BORROW_LIMIT = 3  # default borrow limit for regular members

    def __init__(self, member_id: str, name: str, email: str):
        """
        Initialize a Member.

        Args:
            member_id (str): Unique identifier for the member.
            name (str): Full name of the member.
            email (str): Email address of the member.
        """
        self.member_id = member_id
        self.name = name
        self.email = email
        self._borrowed_books = []          # Encapsulated: accessed via methods
        self._join_date = date.today()

    def get_borrowed_books(self) -> list:
        """Return a copy of the list of currently borrowed book IDs."""
        return list(self._borrowed_books)

    def can_borrow(self) -> bool:
        """Check if the member is allowed to borrow more books."""
        return len(self._borrowed_books) < self.MAX_BORROW_LIMIT

    def borrow_book(self, book_id: str) -> bool:
        """
        Record that the member has borrowed a book.

        Args:
            book_id (str): The ID of the book being borrowed.

        Returns:
            bool: True if recorded successfully, False if borrow limit reached.
        """
        if self.can_borrow():
            self._borrowed_books.append(book_id)
            return True
        return False

    def return_book(self, book_id: str) -> bool:
        """
        Record that the member has returned a book.

        Args:
            book_id (str): The ID of the book being returned.

        Returns:
            bool: True if returned successfully, False if book wasn't borrowed.
        """
        if book_id in self._borrowed_books:
            self._borrowed_books.remove(book_id)
            return True
        return False

    def get_member_type(self) -> str:
        """Return the type of membership. Overridden by subclasses (Polymorphism)."""
        return "Regular"

    def __str__(self) -> str:
        return (f"[{self.member_id}] {self.name} ({self.get_member_type()}) "
                f"| Borrowed: {len(self._borrowed_books)}/{self.MAX_BORROW_LIMIT}")

    def __repr__(self) -> str:
        return f"Member(id={self.member_id!r}, name={self.name!r}, type={self.get_member_type()!r})"


class RegularMember(Member):
    """
    A standard library member with a borrow limit of 3.
    Inherits from Member.
    """

    MAX_BORROW_LIMIT = 3

    def get_member_type(self) -> str:
        return "Regular"


class PremiumMember(Member):
    """
    A premium library member with a higher borrow limit of 7.
    Demonstrates Inheritance — extends Member with extra privileges.
    """

    MAX_BORROW_LIMIT = 7

    def get_member_type(self) -> str:
        return "Premium"

    def __str__(self) -> str:
        base = super().__str__()
        return base + " ⭐"
