class Book:
    def __init__(self, id, title, author, year, available="Yes"):
        self.id = id
        self.title = title
        self.author = author
        self.year = year
        self.available = available

    def show(self):
        status = "Available" if self.available == "Yes" else "Borrowed"
        print(f"{self.id}. {self.title} - {self.author} ({self.year}) → {status}")

    def to_list(self):
        return [self.id, self.title, self.author, self.year, self.available]