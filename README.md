# Library Management System

A multi-file Python project demonstrating Object-Oriented Programming (OOP) concepts
including Abstraction, Encapsulation, Inheritance, and Polymorphism.

---

## Project Structure

```
library_system/
├── book.py          # Book class
├── member.py        # Member base class + RegularMember + PremiumMember
├── library.py       # Library class (core logic)
├── main.py          # Entry point / demo
└── test_library.py  # Unit tests (pytest)
```

---

## OOP Concepts Demonstrated

| Concept | Where |
|---|---|
| **Encapsulation** | `_borrowed_books` and `_books` are private; accessed via methods |
| **Abstraction** | `Library` hides complexity of borrow/return logic behind simple method calls |
| **Inheritance** | `RegularMember` and `PremiumMember` extend the `Member` base class |
| **Polymorphism** | `get_member_type()` behaves differently for Regular vs Premium members |

---

## How to Run

```bash
# Run the demo
python main.py

# Run all unit tests
python -m pytest test_library.py -v
```

---

## Features

- Add and remove books from the catalog
- Register Regular and Premium members
- Borrow and return books with validation
- Search books by title, author, or genre
- Enforces per-member borrow limits (3 for Regular, 7 for Premium)
