from pydantic import BaseModel, EmailStr

class Member(BaseModel):
    member_id: int
    name: str
    email: EmailStr
    phone: str