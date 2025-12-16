import csv
import json
import os

from models.book import Book

folder = "data"
books_file_csv = os.path.join(folder, "books.csv")
books_file_json = os.path.join(folder, "books.json")

def make_folder():
    if not os.path.exists(folder):
        os.makedirs(folder)

def load_books_from_files():
    make_folder()
    all_books = []

    if os.path.exists(books_file_csv):
        try:
            with open(books_file_csv, "r", encoding="utf-8") as file:
                reader = csv.reader(file)
                next(reader, None)  # skip header
                for row in reader:
                    if len(row) == 5:
                        book = Book(int(row[0]), row[1], row[2], int(row[3]), row[4])
                        all_books.append(book)

        except:
            print("Could not read CSV file.")

    if not all_books and os.path.exists(books_file_json):
        try:
            with open(books_file_json, "r", encoding="utf-8") as file:
                data = json.load(file)
                for item in data:
                    book = Book(item["id"], item["title"], item["author"], item["year"], item["available"])
                    all_books.append(book)
        except:
            print("Could not read JSON file.")

    return all_books

def save_books_to_files(books_list):

    make_folder()

    try:
        with open(books_file_csv, "w", encoding="utf-8", newline="") as file:
            writer = csv.writer(file)
            writer.writerow(["ID", "Title", "Author", "Year", "Available"])
            for b in books_list:
                writer.writerow(b.get_list())
    except:
        print("Error saving CSV")

    # Save to JSON
    try:
        data_to_save = []
        for b in books_list:
            data_to_save.append({
                "id": b.book_id,
                "title": b.title,
                "author": b.author,
                "year": b.year,
                "available": b.available
            })
        with open(books_file_json, "w", encoding="utf-8") as file:
            json.dump(data_to_save, file, indent=4)
    except:
        print("Error saving JSON")

def get_number(message):
    while True:
        try:
            num = int(input(message))
            return num
        except:
            print("Please enter a valid number!")

def get_text(message):
    while True:
        text = input(message).strip()
        if text != "":
            return text
        print("This field cannot be empty!")


