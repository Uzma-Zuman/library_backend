from pydantic import BaseModel

class Issue(BaseModel):
    issue_id: int
    member_id: int
    book_id: int

    issue_date: str
    return_date: str

    status: str = "issued"