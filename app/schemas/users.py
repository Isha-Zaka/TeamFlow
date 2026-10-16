from pydantic import BaseModel, Field, EmailStr
from typing import Literal

class UserCreate(BaseModel):
    name: str = Field(min_length=2, max_length=10)
    email: EmailStr


class UserUpdate(BaseModel):
    name: str | None = Field(default=None, min_length=2, max_length=10)


class UserResponse(BaseModel):
    id: int
    name: str
    email: EmailStr
    role: Literal["admin", "manager", "user"]
    is_active: bool