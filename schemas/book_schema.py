from pydantic import BaseModel, Field

class Book(BaseModel):
    book_id: int
    title: str
    author: str
    category: str
    quantity: int = Field(gt=0)
    available: int = Field(ge=0)