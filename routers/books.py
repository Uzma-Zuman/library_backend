from fastapi import APIRouter
from typing import List
from database.mongodb import books_collection
from schemas.book_schema import Book

router = APIRouter(prefix="/books", tags=["Books"])


def serialize(book):
    book["_id"] = str(book["_id"])
    return book


@router.get("/")
def get_books():
    return [serialize(book) for book in books_collection.find()]


@router.get("/{book_id}")
def get_book(book_id: int):

    book = books_collection.find_one({"book_id": book_id})

    if not book:
        return {"message": "Book not found"}

    return serialize(book)


@router.post("/")
def add_book(book: Book):

    books_collection.insert_one(book.dict())

    return {"message": "Book Added Successfully"}


@router.post("/bulk")
def add_multiple_books(books: List[Book]):

    data = [book.dict() for book in books]

    books_collection.insert_many(data)

    return {
        "message": f"{len(data)} Books Added Successfully"
    }


@router.put("/{book_id}")
def update_book(book_id: int, book: Book):

    books_collection.update_one(
        {"book_id": book_id},
        {"$set": book.dict()}
    )

    return {"message": "Book Updated Successfully"}


@router.delete("/{book_id}")
def delete_book(book_id: int):

    books_collection.delete_one({"book_id": book_id})

    return {"message": "Book Deleted Successfully"}


@router.get("/search/{keyword}")
def search_book(keyword: str):

    result = books_collection.find({
        "$or": [
            {"title": {"$regex": keyword, "$options": "i"}},
            {"author": {"$regex": keyword, "$options": "i"}},
            {"category": {"$regex": keyword, "$options": "i"}}
        ]
    })

    return [serialize(book) for book in result]