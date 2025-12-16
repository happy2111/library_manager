from utils import *

books = load_books_from_files()

def add_new_book():
    print("\n--- Add New Book ---")
    title = get_text("Title: ")
    author = get_text("Author: ")
    year = get_number("Year: ")
    new_id = 1
    if books:
        new_id = max(b.book_id for b in books) + 1
    new_book = Book(new_id, title, author, year, "Yes")
    books.append(new_book)
    print("Book added successfully!")

def show_all_books():
    print("\n--- All Books ---")
    if not books:
        print("No books in library")
        return
    for b in books:
        b.show_book()

def update_book_info():
    show_all_books()
    if not books:
        return
    book_id = get_number("Enter book ID to update: ")
    for b in books:
        if b.book_id == book_id:
            print("Leave blank if you don't want to change")
            new_title = input(f"New title ({b.title}): ").strip()
            new_author = input(f"New author ({b.author}): ").strip()
            if new_title:
                b.title = new_title
            if new_author:
                b.author = new_author
            print("Book updated!")
            return
    print("Book not found")

def delete_book():
    show_all_books()
    if not books:
        return
    book_id = get_number("Enter book ID to delete: ")
    for i in range(len(books)):
        if books[i].book_id == book_id:
            if books[i].available == "No":
                print("Cannot delete borrowed book!")
                return
            books.pop(i)
            print("Book deleted!")
            return
    print("Book not found")

def borrow_book():
    show_all_books()
    if not books:
        return
    book_id = get_number("Enter book ID to borrow: ")
    for b in books:
        if b.book_id == book_id:
            if b.available == "No":
                print("Book is already borrowed!")
            else:
                b.available = "No"
                print("Book borrowed!")
            return
    print("Book not found")

def return_book():
    show_all_books()
    if not books:
        return
    book_id = get_number("Enter book ID to return: ")
    for b in books:
        if b.book_id == book_id:
            if b.available == "Yes":
                print("Book is already available")
            else:
                b.available = "Yes"
                print("Book returned!")
            return
    print("Book not found")

# Analysis functions
def sort_by_title():
    print("\n--- Books sorted by title ---")
    sorted_list = sorted(books, key=lambda x: x.title.lower())
    for b in sorted_list:
        b.show_book()

def show_available_only():
    print("\n--- Only available books ---")
    found = False
    for b in books:
        if b.available == "Yes":
            b.show_book()
            found = True
    if not found:
        print("No available books")

def count_borrowed():
    count = 0
    for b in books:
        if b.available == "No":
            count += 1
    print(f"\nBorrowed books: {count}")

def show_menu():
    print("\n" + "="*40)
    print("         LIBRARY MANAGER")
    print("="*40)
    print("1. Add book")
    print("2. Show all books")
    print("3. Update book")
    print("4. Delete book")
    print("5. Borrow book")
    print("6. Return book")
    print("7. Sort books by title")
    print("8. Show only available books")
    print("9. Count borrowed books")
    print("0. Exit and save")
    print("="*40)

def main():
    print("Welcome to Library Manager!")

    while True:
        show_menu()
        choice = input("Choose option: ")

        if choice == "1":
            add_new_book()
        elif choice == "2":
            show_all_books()
        elif choice == "3":
            update_book_info()
        elif choice == "4":
            delete_book()
        elif choice == "5":
            borrow_book()
        elif choice == "6":
            return_book()
        elif choice == "7":
            sort_by_title()
        elif choice == "8":
            show_available_only()
        elif choice == "9":
            count_borrowed()
        elif choice == "0":
            save_books_to_files(books)
            print("Data saved. Goodbye!")
            break
        else:
            print("Wrong choice! Try again.")

if __name__ == "__main__":
    main()