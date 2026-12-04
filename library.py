import json
from pathlib import Path

DATA_FILE = Path(__file__).with_name("books.json")


def load_books():
    if DATA_FILE.exists():
        return json.loads(DATA_FILE.read_text(encoding="utf-8"))
    return []


books = load_books()


def save_books():
    DATA_FILE.write_text(json.dumps(books, indent=4), encoding="utf-8")


def add_book():
    title = input("Enter book title: ").strip()
    author = input("Enter author name: ").strip()

    if not title or not author:
        print("Title and author cannot be empty.")
        return

    book_id = max(
        (book["id"] for book in books), default=0
    ) + 1

    books.append({
        "id": book_id,
        "title": title,
        "author": author,
        "issued": False
    })

    save_books()
    print("Book added successfully!")


def view_books():
    if not books:
        print("No books available.")
        return
    print("\nID | Title | Author | Status")
    for book in books:
        status = "Issued" if book["issued"] else "Available"
        print(f'{book["id"]} | {book["title"]} | {book["author"]} | {status}')


def change_status(issue):
    book_id = input("Enter book ID: ").strip()
    for book in books:
        if str(book["id"]) == book_id:
            if book["issued"] == issue:
                print("Book is already issued." if issue else "Book is not issued.")
                return
            book["issued"] = issue
            save_books()
            print("Book issued successfully!" if issue else "Book returned successfully!")
            return
    print("Book not found.")


def main():
    while True:
        print("\n--- LIBRARY MANAGEMENT SYSTEM ---")
        print("1. Add Book")
        print("2. View Books")
        print("3. Issue Book")
        print("4. Return Book")
        print("5. Exit")
        choice = input("Enter choice: ")

        if choice == "1":
            add_book()
        elif choice == "2":
            view_books()
        elif choice == "3":
            change_status(True)
        elif choice == "4":
            change_status(False)
        elif choice == "5":
            print("Thank you!")
            break
        else:
            print("Invalid choice.")


if __name__ == "__main__":
    main()
