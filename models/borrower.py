class Borrower:
    def __init__(self, borrower_id, name):
        self.borrower_id = borrower_id
        self.name = name

    def to_dict(self):
        return {"borrower_id": self.borrower_id, "name": self.name}

    @classmethod
    def from_dict(cls, data):
        return cls(data["borrower_id"], data["name"])

    def __str__(self):
        return f"[{self.borrower_id}] {self.name}"