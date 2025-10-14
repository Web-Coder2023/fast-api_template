import uvicorn
import os
from dotenv import load_dotenv
from fastapi import FastAPI
from typing import List
from model.books import Book
from services.book_loader import load_books

app = FastAPI()

books: List[Book] = load_books()

@app.get("/books", response_model=List[Book])
def get_books():
    return books