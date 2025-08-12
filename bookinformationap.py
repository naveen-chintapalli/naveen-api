""". Book Information API
 
Description: Manage a list of books with title, author, and published year.
 
Features:
 
Add a new book.
 
Retrieve all books.
 
Search a book by title.
 
Delete a book."""

from fastapi import FastAPI, HTTPException, Query
from pydantic import BaseModel
from typing import List

app = FastAPI(
    title="📚 Book Information API",
    description="Manage a list of books with title, author, and published year.",
    version="1.0.0"
)


class Book(BaseModel):
    id: int
    title: str
    author: str
    year: int

class BookCreate(BaseModel):
    title: str
    author: str
    year: int


books: List[Book] = []
book_id_counter = 1


@app.post("/books", response_model=Book, tags=["Books"])
def add_book(book_data: BookCreate):
    global book_id_counter
    new_book = Book(id=book_id_counter, **book_data.dict())
    books.append(new_book)
    book_id_counter += 1
    return new_book


@app.get("/books", response_model=List[Book], tags=["Books"])
def get_all_books():
    return books


@app.get("/books/search", response_model=List[Book], tags=["Books"])
def search_book(title: str = Query(..., description="Title to search for")):
    result = [book for book in books if title.lower() in book.title.lower()]
    if not result:
        raise HTTPException(status_code=404, detail="No books found with that title.")
    return result


@app.delete("/books/{book_id}", tags=["Books"])
def delete_book(book_id: int):
    for i, book in enumerate(books):
        if book.id == book_id:
            books.pop(i)
            return {"message": "Book deleted successfully"}
    raise HTTPException(status_code=404, detail="Book not found")


