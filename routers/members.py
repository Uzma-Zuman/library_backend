from fastapi import APIRouter
from typing import List
from database.mongodb import members_collection
from schemas.member_schema import Member

router = APIRouter(prefix="/members", tags=["Members"])


def serialize(member):
    member["_id"] = str(member["_id"])
    return member


@router.get("/")
def get_members():
    return [serialize(m) for m in members_collection.find()]


@router.get("/{member_id}")
def get_member(member_id: int):

    member = members_collection.find_one(
        {"member_id": member_id}
    )

    if not member:
        return {"message": "Member Not Found"}

    return serialize(member)


@router.post("/")
def add_member(member: Member):

    members_collection.insert_one(member.dict())

    return {"message": "Member Added Successfully"}


@router.post("/bulk")
def add_multiple_members(members: List[Member]):

    data = [member.dict() for member in members]

    members_collection.insert_many(data)

    return {
        "message": f"{len(data)} Members Added Successfully"
    }


@router.put("/{member_id}")
def update_member(member_id: int, member: Member):

    members_collection.update_one(
        {"member_id": member_id},
        {"$set": member.dict()}
    )

    return {"message": "Member Updated Successfully"}


@router.delete("/{member_id}")
def delete_member(member_id: int):

    members_collection.delete_one(
        {"member_id": member_id}
    )

    return {"message": "Member Deleted Successfully"}


@router.get("/search/{keyword}")
def search_member(keyword: str):

    result = members_collection.find({
        "$or": [
            {"name": {"$regex": keyword, "$options": "i"}},
            {"email": {"$regex": keyword, "$options": "i"}},
            {"phone": {"$regex": keyword, "$options": "i"}}
        ]
    })

    return [serialize(m) for m in result]