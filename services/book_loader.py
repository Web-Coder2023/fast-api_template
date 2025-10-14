import json
from pathlib import Path
from typing import List
from model.books import Book

DATA_FILE = Path("data/books.json")

def load_books() -> List[Book]:
    with DATA_FILE.open(encoding="utf-8") as f:
        data = json.load(f)
        return [Book(**item) for item in data]
