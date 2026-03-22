
from typing import List
from fastapi import APIRouter, status, HTTPException
from src.books.books_data import books
from src.books.schemas import Book, BookUpdateModel


book_router = APIRouter()


#  fetch all books
@book_router.get("/")
async def get_all_books(response_model = List[Book]):
    return books

# create a new book record
@book_router.post("/")
async def create_a_book(book_data: Book, status_code = status.HTTP_201_CREATED) -> dict:
    new_book = book_data.model_dump()
    
    books.append(new_book)
    return new_book

# get a single / specific book
@book_router.get("/{book_id}")
async def get_book(book_id: int) -> dict:
    for book in books:
        if book['id'] == book_id:
            return book
        
    raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Error not found.")


# updating a book information
# get a single / specific book
@book_router.patch("/{book_id}")
async def update_book(book_id: int, book_update_data: BookUpdateModel):
    for book in books:
        if book['id'] == book_id:
            book['title'] = book_update_data.title
            book['author'] = book_update_data.author
            book['publisher'] = book_update_data.publisher
            book['page_count'] = book_update_data.page_count
            book['language'] = book_update_data.language
            
            return book
    
    raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Book not found") 

# delete a book record

# get a single / specific book
@book_router.delete("/{book_id}")
async def delete_book(book_id: int):
    
    for book in books:
        if book['id'] == book_id:
            books.remove(book)
            
            return {"message":"Book is successfully deleted"}
    
    raise HTTPException(status_code=status.HTTP_204_NO_CONTENT, detail="Book deleted successfully")
