from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import List

app = FastAPI(title="Library CRUD API")

class Book(BaseModel):
    id: int
    title: str
    author: str
    year: int


books_db: List[Book] = []


@app.post("/books/", response_model=Book)
def add_book(book: Book):
    for b in books_db:
        if b.id == book.id:
            raise HTTPException(status_code=400, detail="Book with this ID already exists.")
    books_db.append(book)
    return book
-
@app.get("/books/", response_model=List[Book])
def view_books():
    return books_db

@app.get("/books/{book_id}", response_model=Book)
def get_book(book_id: int):
    for book in books_db:
        if book.id == book_id:
            return book
    raise HTTPException(status_code=404, detail="Book not found.")

@app.delete("/books/{book_id}", response_model=dict)
def delete_book(book_id: int):
    for book in books_db:
        if book.id == book_id:
            books_db.remove(book)
            return {"message": f"Book with ID {book_id} deleted successfully."}
    raise HTTPException(status_code=404, detail="Book not found.")
