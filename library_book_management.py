"""
MINI PROJECT: Library Book Management System
------------------------------------------------
Topic     : Functions & File Handling
            (Functions, Modules, File I/O, Exception Handling, OOP Basics)
Author    : Dilip Kumar
Description:
    Add, remove, search, and display books stored persistently in a CSV file.
    Every operation is wrapped in its own function, uses the built-in `csv`
    and `os` modules for file handling, and uses try-except blocks to
    gracefully handle FileNotFoundError and other exceptions.

Concepts used:
    - Functions      : one function per operation (add/remove/search/display/update)
    - Modules        : csv, os (standard library)
    - File I/O       : reading/writing records to library_books.csv
    - Exception Handling : try-except-finally for FileNotFoundError, ValueError
    - OOP Basics     : Book class with __init__ and __str__ methods
"""

import csv
import os

FILE_NAME = "library_books.csv"
FIELD_NAMES = ["BookID", "Title", "Author", "Genre", "Copies"]


# ---------------------- OOP Basics: Book Class ----------------------
class Book:
    """Represents a single book record. Demonstrates basic OOP concepts."""

    def __init__(self, book_id, title, author, genre, copies):
        self.book_id = book_id
        self.title = title
        self.author = author
        self.genre = genre
        self.copies = int(copies)

    def to_dict(self):
        """Converts the Book object into a dictionary (for CSV writing)."""
        return {
            "BookID": self.book_id,
            "Title": self.title,
            "Author": self.author,
            "Genre": self.genre,
            "Copies": self.copies,
        }

    def __str__(self):
        """Defines how a Book object is printed/displayed."""
        return (f"ID: {self.book_id:<6} | Title: {self.title:<25} | "
                f"Author: {self.author:<20} | Genre: {self.genre:<15} | "
                f"Copies: {self.copies}")


# ---------------------- File Handling Functions ----------------------
def initialize_file():
    """
    Creates the CSV file with headers if it doesn't already exist.
    Uses try-except to handle any file access issues.
    """
    try:
        if not os.path.exists(FILE_NAME):
            with open(FILE_NAME, mode="w", newline="") as file:
                writer = csv.DictWriter(file, fieldnames=FIELD_NAMES)
                writer.writeheader()
            print(f"'{FILE_NAME}' created successfully.\n")
    except IOError as e:
        print(f"Error creating file: {e}")


def load_books():
    """
    Reads all books from the CSV file and returns a list of Book objects.
    Handles FileNotFoundError explicitly, as required by the project spec.
    """
    books = []
    try:
        with open(FILE_NAME, mode="r", newline="") as file:
            reader = csv.DictReader(file)
            for row in reader:
                book = Book(row["BookID"], row["Title"], row["Author"],
                            row["Genre"], row["Copies"])
                books.append(book)
    except FileNotFoundError:
        print(f"'{FILE_NAME}' not found. Creating a new file...")
        initialize_file()
    except Exception as e:
        print(f"Unexpected error while loading books: {e}")

    return books


def save_books(books):
    """Writes the full list of Book objects back to the CSV file."""
    try:
        with open(FILE_NAME, mode="w", newline="") as file:
            writer = csv.DictWriter(file, fieldnames=FIELD_NAMES)
            writer.writeheader()
            for book in books:
                writer.writerow(book.to_dict())
    except IOError as e:
        print(f"Error saving books: {e}")


# ---------------------- Core Operations ----------------------
def add_book():
    """Adds a new book record to the CSV file."""
    books = load_books()

    book_id = input("Enter Book ID: ").strip()

    # Check for duplicate ID
    for book in books:
        if book.book_id == book_id:
            print(f"A book with ID '{book_id}' already exists.\n")
            return

    title = input("Enter Title: ").strip().title()
    author = input("Enter Author: ").strip().title()
    genre = input("Enter Genre: ").strip().title()

    try:
        copies = int(input("Enter Number of Copies: ").strip())
        if copies < 0:
            raise ValueError("Copies cannot be negative.")
    except ValueError as e:
        print(f"Invalid input for copies: {e}\n")
        return

    new_book = Book(book_id, title, author, genre, copies)
    books.append(new_book)
    save_books(books)
    print(f"Book '{title}' added successfully.\n")


def remove_book():
    """Removes a book record by Book ID."""
    books = load_books()
    book_id = input("Enter Book ID to remove: ").strip()

    updated_books = [book for book in books if book.book_id != book_id]

    if len(updated_books) == len(books):
        print(f"No book found with ID '{book_id}'.\n")
        return

    save_books(updated_books)
    print(f"Book with ID '{book_id}' removed successfully.\n")


def search_book():
    """Searches for books by ID, Title, or Author (case-insensitive)."""
    books = load_books()

    if not books:
        print("No books available in the library.\n")
        return

    keyword = input("Enter Book ID, Title, or Author to search: ").strip().lower()

    results = [
        book for book in books
        if keyword in book.book_id.lower()
        or keyword in book.title.lower()
        or keyword in book.author.lower()
    ]

    if results:
        print(f"\nFound {len(results)} matching book(s):")
        for book in results:
            print(book)
        print()
    else:
        print(f"No books found matching '{keyword}'.\n")


def update_copies():
    """Updates the number of copies available for a specific book."""
    books = load_books()
    book_id = input("Enter Book ID to update copies: ").strip()

    for book in books:
        if book.book_id == book_id:
            try:
                new_copies = int(input(f"Enter new copy count for '{book.title}': "))
                if new_copies < 0:
                    raise ValueError("Copies cannot be negative.")
                book.copies = new_copies
                save_books(books)
                print("Copies updated successfully.\n")
            except ValueError as e:
                print(f"Invalid input: {e}\n")
            return

    print(f"No book found with ID '{book_id}'.\n")


def display_all_books():
    """Displays all books currently stored in the CSV file."""
    books = load_books()

    if not books:
        print("No books available in the library.\n")
        return

    print("\n" + "=" * 100)
    print("LIBRARY BOOK RECORDS")
    print("=" * 100)
    for book in books:
        print(book)
    print("=" * 100 + "\n")


# ---------------------- Menu ----------------------
def show_menu():
    print("=" * 45)
    print("     LIBRARY BOOK MANAGEMENT SYSTEM")
    print("=" * 45)
    print("1. Add Book")
    print("2. Remove Book")
    print("3. Search Book")
    print("4. Update Copies")
    print("5. Display All Books")
    print("6. Exit")
    print("=" * 45)


def main():
    initialize_file()

    while True:
        show_menu()
        choice = input("Enter your choice (1-6): ").strip()

        if choice == "1":
            add_book()
        elif choice == "2":
            remove_book()
        elif choice == "3":
            search_book()
        elif choice == "4":
            update_copies()
        elif choice == "5":
            display_all_books()
        elif choice == "6":
            print("\nExiting Library Book Management System. Goodbye!")
            break
        else:
            print("Invalid choice. Please select between 1 and 6.\n")


if __name__ == "__main__":
    main()
