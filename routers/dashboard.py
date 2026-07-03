from fastapi import APIRouter
from database.mongodb import (
    books_collection,
    members_collection,
    issues_collection
)

router = APIRouter(
    prefix="/dashboard",
    tags=["Dashboard"]
)


@router.get("/stats")
def stats():

    total_books = books_collection.count_documents({})
    total_members = members_collection.count_documents({})
    total_issues = issues_collection.count_documents({})

    available_books = 0

    for book in books_collection.find():
        available_books += book["available"]

    return {
        "total_books": total_books,
        "total_members": total_members,
        "issued_books": total_issues,
        "available_books": available_books
    }


@router.get("/recent-issues")
def recent_issues():

    issues = list(
        issues_collection.find().sort("_id", -1).limit(5)
    )

    for issue in issues:
        issue["_id"] = str(issue["_id"])

    return issues