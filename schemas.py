
from pydantic import BaseModel, EmailStr
from typing import Optional


class User(BaseModel):
    name: str
    email_id: EmailStr
    mobile_number: str
    job_post: str


class UserUpdate(BaseModel):
    name: Optional[str] = None
    mobile_number: Optional[str] = None
    job_post: Optional[str] = None
