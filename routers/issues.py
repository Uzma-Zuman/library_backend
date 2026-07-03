from fastapi import APIRouter
from typing import List

from database.mongodb import (
    issues_collection,
    books_collection
)

from schemas.issue_schema import Issue

router = APIRouter(
    prefix="/issues",
    tags=["Issues"]
)


def serialize(issue):
    issue["_id"] = str(issue["_id"])
    return issue


@router.get("/")
def get_issues():
    return [serialize(i) for i in issues_collection.find()]


@router.get("/{issue_id}")
def get_issue(issue_id: int):

    issue = issues_collection.find_one(
        {"issue_id": issue_id}
    )

    if not issue:
        return {"message": "Issue Not Found"}

    return serialize(issue)


@router.post("/")
def issue_book(issue: Issue):

    book = books_collection.find_one(
        {"book_id": issue.book_id}
    )

    if not book:
        return {"error": "Book Not Found"}

    if book["available"] <= 0:
        return {"error": "Book Out Of Stock"}

    issues_collection.insert_one(issue.dict())

    books_collection.update_one(
        {"book_id": issue.book_id},
        {"$inc": {"available": -1}}
    )

    return {"message": "Book Issued Successfully"}


@router.post("/bulk")
def issue_multiple_books(issues: List[Issue]):

    data = []

    for issue in issues:

        book = books_collection.find_one(
            {"book_id": issue.book_id}
        )

        if book and book["available"] > 0:

            data.append(issue.dict())

            books_collection.update_one(
                {"book_id": issue.book_id},
                {"$inc": {"available": -1}}
            )

    if data:
        issues_collection.insert_many(data)

    return {
        "message": f"{len(data)} Issues Added Successfully"
    }


@router.put("/return/{issue_id}")
def return_book(issue_id: int):

    issue = issues_collection.find_one(
        {"issue_id": issue_id}
    )

    if not issue:
        return {"error": "Issue Not Found"}

    issues_collection.update_one(
        {"issue_id": issue_id},
        {"$set": {"status": "returned"}}
    )

    books_collection.update_one(
        {"book_id": issue["book_id"]},
        {"$inc": {"available": 1}}
    )

    return {"message": "Book Returned Successfully"}


@router.delete("/{issue_id}")
def delete_issue(issue_id: int):

    issues_collection.delete_one(
        {"issue_id": issue_id}
    )

    return {"message": "Issue Deleted Successfully"}