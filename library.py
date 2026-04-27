"""
library.py
Defines the Library class that manages books and members.
Acts as the central controller of the system.
"""

from book import Book
from member import Member


class Library:
    """
    Manages the collection of books and registered members.
    Demonstrates: Encapsulation, Composition, and Algorithmic Thinking.
    """

    def __init__(self, name: str):
        """
        Initialize the Library.

        Args:
            name (str): Name of the library.
        """
        self.name = name
        self._books = {}      # book_id -> Book
        self._members = {}    # member_id -> Member

    # ── Book Management ────────────────────────────────────────────────────────

    def add_book(self, book: Book) -> None:
        """Add a new book to the library catalog."""
        if book.book_id in self._books:
            print(f"  [!] Book ID '{book.book_id}' already exists.")
            return
        self._books[book.book_id] = book
        print(f"  [+] Added: {book}")

    def remove_book(self, book_id: str) -> None:
        """Remove a book from the catalog by its ID."""
        if book_id in self._books:
            removed = self._books.pop(book_id)
            print(f"  [-] Removed: '{removed.title}'")
        else:
            print(f"  [!] Book ID '{book_id}' not found.")

    def search_by_title(self, keyword: str) -> list:
        """
        Search books by title keyword (case-insensitive).

        Args:
            keyword (str): Search term.

        Returns:
            list: Matching Book objects.
        """
        keyword = keyword.lower()
        return [b for b in self._books.values() if keyword in b.title.lower()]

    def search_by_author(self, author: str) -> list:
        """Search books by author name (case-insensitive)."""
        author = author.lower()
        return [b for b in self._books.values() if author in b.author.lower()]

    def search_by_genre(self, genre: str) -> list:
        """Search books by genre (case-insensitive)."""
        genre = genre.lower()
        return [b for b in self._books.values() if genre in b.genre.lower()]

    def list_all_books(self) -> None:
        """Print all books in the catalog."""
        if not self._books:
            print("  No books in catalog.")
            return
        print(f"\n  {'─'*60}")
        for book in self._books.values():
            print(f"  {book}")
        print(f"  {'─'*60}")

    # ── Member Management ──────────────────────────────────────────────────────

    def register_member(self, member: Member) -> None:
        """Register a new library member."""
        if member.member_id in self._members:
            print(f"  [!] Member ID '{member.member_id}' already exists.")
            return
        self._members[member.member_id] = member
        print(f"  [+] Registered: {member}")

    def list_all_members(self) -> None:
        """Print all registered members."""
        if not self._members:
            print("  No members registered.")
            return
        print(f"\n  {'─'*60}")
        for member in self._members.values():
            print(f"  {member}")
        print(f"  {'─'*60}")

    # ── Borrow & Return ────────────────────────────────────────────────────────

    def borrow_book(self, member_id: str, book_id: str) -> bool:
        """
        Process a borrow request from a member.

        Steps (Algorithmic decomposition):
          1. Validate member exists.
          2. Validate book exists.
          3. Check member borrow limit.
          4. Check book availability.
          5. Update both member record and book copy count.

        Args:
            member_id (str): ID of the borrowing member.
            book_id (str): ID of the book to borrow.

        Returns:
            bool: True if borrow was successful.
        """
        # Step 1: Check member
        member = self._members.get(member_id)
        if not member:
            print(f"  [!] Member '{member_id}' not found.")
            return False

        # Step 2: Check book
        book = self._books.get(book_id)
        if not book:
            print(f"  [!] Book '{book_id}' not found.")
            return False

        # Step 3: Check borrow limit
        if not member.can_borrow():
            print(f"  [!] {member.name} has reached the borrow limit.")
            return False

        # Step 4: Check availability
        if not book.is_available():
            print(f"  [!] '{book.title}' is currently unavailable.")
            return False

        # Step 5: Process borrow
        book.borrow()
        member.borrow_book(book_id)
        print(f"  [✓] '{book.title}' successfully borrowed by {member.name}.")
        return True

    def return_book(self, member_id: str, book_id: str) -> bool:
        """
        Process a return from a member.

        Args:
            member_id (str): ID of the returning member.
            book_id (str): ID of the book being returned.

        Returns:
            bool: True if return was successful.
        """
        member = self._members.get(member_id)
        if not member:
            print(f"  [!] Member '{member_id}' not found.")
            return False

        book = self._books.get(book_id)
        if not book:
            print(f"  [!] Book '{book_id}' not found.")
            return False

        if not member.return_book(book_id):
            print(f"  [!] {member.name} did not borrow '{book.title}'.")
            return False

        book.return_book()
        print(f"  [✓] '{book.title}' returned by {member.name}. Thank you!")
        return True

    def __str__(self) -> str:
        return (f"Library: {self.name} | "
                f"Books: {len(self._books)} | Members: {len(self._members)}")
