"""
book.py
Defines the Book class representing a book in the library.
"""


class Book:
    """Represents a single book in the library."""

    def __init__(self, book_id: str, title: str, author: str, genre: str, copies: int = 1):
        """
        Initialize a Book object.

        Args:
            book_id (str): Unique identifier for the book.
            title (str): Title of the book.
            author (str): Author of the book.
            genre (str): Genre/category of the book.
            copies (int): Total number of copies available. Defaults to 1.
        """
        self.book_id = book_id
        self.title = title
        self.author = author
        self.genre = genre
        self.total_copies = copies
        self.available_copies = copies

    def is_available(self) -> bool:
        """Return True if at least one copy is available for borrowing."""
        return self.available_copies > 0

    def borrow(self) -> bool:
        """
        Reduce available copies by 1 when a book is borrowed.

        Returns:
            bool: True if borrow was successful, False if no copies available.
        """
        if self.is_available():
            self.available_copies -= 1
            return True
        return False

    def return_book(self) -> bool:
        """
        Increase available copies by 1 when a book is returned.

        Returns:
            bool: True if return was successful, False if all copies already returned.
        """
        if self.available_copies < self.total_copies:
            self.available_copies += 1
            return True
        return False

    def __str__(self) -> str:
        status = "Available" if self.is_available() else "Not Available"
        return (f"[{self.book_id}] '{self.title}' by {self.author} "
                f"| Genre: {self.genre} | Copies: {self.available_copies}/{self.total_copies} | {status}")

    def __repr__(self) -> str:
        return f"Book(id={self.book_id!r}, title={self.title!r}, author={self.author!r})"
