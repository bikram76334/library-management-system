"""
main.py
Entry point for the Library Management System.
Demonstrates the full system working together.
"""

from library import Library
from book import Book
from member import RegularMember, PremiumMember


def main():
    print("=" * 62)
    print("       LIBRARY MANAGEMENT SYSTEM")
    print("=" * 62)

    # ── Setup Library ──────────────────────────────────────────────
    lib = Library("City Central Library")
    print(f"\n  {lib}\n")

    # ── Add Books ──────────────────────────────────────────────────
    print(">>> Adding Books:")
    lib.add_book(Book("B001", "Clean Code",               "Robert C. Martin", "Programming", 3))
    lib.add_book(Book("B002", "The Pragmatic Programmer",  "Andrew Hunt",       "Programming", 2))
    lib.add_book(Book("B003", "Intro to Algorithms",       "Thomas Cormen",     "Computer Science", 2))
    lib.add_book(Book("B004", "Design Patterns",           "Gang of Four",      "Programming", 1))
    lib.add_book(Book("B005", "Sapiens",                   "Yuval Noah Harari", "History", 4))

    # ── Register Members ───────────────────────────────────────────
    print("\n>>> Registering Members:")
    lib.register_member(RegularMember("M001", "Bikram  Sharma",  "alice@mail.com"))
    lib.register_member(PremiumMember("M002", "Gbob Thapa",     "bob@mail.com"))
    lib.register_member(RegularMember("M003", "harka Rai",     "clara@mail.com"))

    # ── List All Books ─────────────────────────────────────────────
    print("\n>>> All Books in Catalog:")
    lib.list_all_books()

    # ── Borrow Books ───────────────────────────────────────────────
    print("\n>>> Borrowing Books:")
    lib.borrow_book("M001", "B001")
    lib.borrow_book("M001", "B002")
    lib.borrow_book("M001", "B003")
    lib.borrow_book("M001", "B004")   # Should fail — regular limit is 3
    lib.borrow_book("M002", "B004")   # Premium member — should succeed
    lib.borrow_book("M999", "B001")   # Should fail — member not found

    # ── Search ─────────────────────────────────────────────────────
    print("\n>>> Search by genre 'Programming':")
    results = lib.search_by_genre("Programming")
    for b in results:
        print(f"  {b}")

    print("\n>>> Search by author 'cormen':")
    results = lib.search_by_author("cormen")
    for b in results:
        print(f"  {b}")

    # ── Return Books ───────────────────────────────────────────────
    print("\n>>> Returning Books:")
    lib.return_book("M001", "B001")
    lib.return_book("M001", "B005")   # Should fail — never borrowed

    # ── Final State ────────────────────────────────────────────────
    print("\n>>> Current Book Availability:")
    lib.list_all_books()

    print("\n>>> Current Members:")
    lib.list_all_members()

    print("\n" + "=" * 62)
    print("  Demo complete.")
    print("=" * 62)


if __name__ == "__main__":
    main()
