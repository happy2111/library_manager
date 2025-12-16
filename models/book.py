class Book:
    def __init__(self, book_id, title, author, year, available="Yes"):
        self.book_id = book_id
        self.title = title
        self.author = author
        self.year = year
        self.available = available


    def show_book(self):
        status = "Available" if self.available == "Yes" else "Borrowed"
        print(f"{self.book_id}. {self.title} - {self.author} ({self.year}) → {status}")

    def get_list(self):
        return [self.book_id, self.title, self.author, self.year, self.available]