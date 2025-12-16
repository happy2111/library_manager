from models.book import Book
from utils import *

books = load_books()

def add_book():
    print("\n--- Добавление книги ---")
    title = get_text("Название: ")
    author = get_text("Автор: ")
    year = get_number("Год: ", 1000)
    new_id = 1 if not books else max(b.id for b in books) + 1
    book = Book(new_id, title, author, year, "Yes")
    books.append(book)
    print("Книга добавлена!")

def show_all_books():
    print("\n--- Все книги ---")
    if not books:
        print("Библиотека пуста")
        return
    for b in books:
        b.show()

def update_book():
    show_all_books()
    id = get_number("Введите ID книги для изменения: ")
    for b in books:
        if b.id == id:
            print("Оставьте пустым, если не хотите менять")
            new_title = input(f"Новое название ({b.title}): ").strip()
            new_author = input(f"Новый автор ({b.author}): ").strip()
            if new_title: b.title = new_title
            if new_author: b.author = new_author
            print("Книга обновлена!")
            return
    print("Книга не найдена")

def delete_book():
    show_all_books()
    id = get_number("Введите ID книги для удаления: ")
    for i, b in enumerate(books):
        if b.id == id:
            if b.available == "No":
                print("Нельзя удалить выданную книгу!")
                return
            books.pop(i)
            print("Книга удалена")
            return
    print("Книга не найдена")

def borrow_book():
    show_all_books()
    id = get_number("ID книги для выдачи: ")
    for b in books:
        if b.id == id:
            if b.available == "No":
                print("Книга уже выдана!")
            else:
                b.available = "No"
                print("Книга выдана!")
            return
    print("Книга не найдена")

def return_book():
    show_all_books()
    id = get_number("ID книги для возврата: ")
    for b in books:
        if b.id == id:
            if b.available == "Yes":
                print("Книга и так в библиотеке")
            else:
                b.available = "Yes"
                print("Книга возвращена!")
            return

# === ТРИ АНАЛИТИЧЕСКИЕ ФУНКЦИИ ===
def analysis_sort_by_title():
    print("\n--- Книги по алфавиту ---")
    sorted_books = sorted(books, key=lambda x: x.title.lower())
    for b in sorted_books:
        b.show()

def analysis_available_only():
    print("\n--- Только доступные книги ---")
    count = 0
    for b in books:
        if b.available == "Yes":
            b.show()
            count += 1
    if count == 0:
        print("Нет доступных книг")

def analysis_borrowed_count():
    borrowed = sum(1 for b in books if b.available == "No")
    print(f"\nНа руках у читателей: {borrowed} книг(и)")

def main():
    print("Добро пожаловать в библиотеку!")

    while True:
        show_menu()
        choice = input("Выберите пункт: ")

        if choice == "1":
            add_book()
        elif choice == "2":
            show_all_books()
        elif choice == "3":
            update_book()
        elif choice == "4":
            delete_book()
        elif choice == "5":
            borrow_book()
        elif choice == "6":
            return_book()
        elif choice == "7":
            analysis_sort_by_title()
        elif choice == "8":
            analysis_available_only()
        elif choice == "9":
            analysis_borrowed_count()
        elif choice == "0":
            save_books(books)
            print("Данные сохранены. До свидания!")
            break
        else:
            print("Неверный выбор!")

if __name__ == "__main__":
    main()