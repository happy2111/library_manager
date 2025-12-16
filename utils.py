import csv
import os

DATA_FOLDER = "data"
BOOKS_FILE = os.path.join(DATA_FOLDER, "books.csv")
BORROWERS_FILE = os.path.join(DATA_FOLDER, "borrowers.csv")

def create_data_folder():
    if not os.path.exists(DATA_FOLDER):
        os.makedirs(DATA_FOLDER)

def load_books():
    create_data_folder()
    books = []
    if os.path.exists(BOOKS_FILE):
        try:
            with open(BOOKS_FILE, "r", encoding="utf-8") as f:
                reader = csv.reader(f)
                next(reader, None)  # пропустить заголовок
                for row in reader:
                    if row:
                        book = Book(int(row[0]), row[1], row[2], int(row[3]), row[4])
                        books.append(book)
        except:
            print("Не удалось загрузить книги. Начинаем с пустой библиотеки.")
    return books

def save_books(books):
    with open(BOOKS_FILE, "w", encoding="utf-8", newline='') as f:
        writer = csv.writer(f)
        writer.writerow(["ID", "Title", "Author", "Year", "Available"])
        for book in books:
            writer.writerow(book.to_list())

def get_number(text, min_val=None):
    while True:
        try:
            num = int(input(text))
            if min_val is not None and num < min_val:
                print(f"Число должно быть не меньше {min_val}")
                continue
            return num
        except:
            print("Введите правильное число!")

def get_text(text):
    while True:
        s = input(text).strip()
        if s != "":
            return s
        print("Поле не может быть пустым!")

def show_menu():
    print("\n" + "="*40)
    print("     БИБЛИОТЕКА - МЕНЮ")
    print("="*40)
    print("1. Добавить книгу")
    print("2. Показать все книги")
    print("3. Изменить книгу")
    print("4. Удалить книгу")
    print("5. Выдать книгу")
    print("6. Вернуть книгу")
    print("7. Анализ: книги по алфавиту")
    print("8. Анализ: только доступные книги")
    print("9. Анализ: сколько книг выдано")
    print("0. Выход и сохранение")
    print("="*40)