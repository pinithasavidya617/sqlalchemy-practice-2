# app/schemas.py
from pydantic import BaseModel, EmailStr
from typing import List, Optional

class PostBase(BaseModel):
    title: str
    content: Optional[str] = None

class PostCreate(PostBase):
    pass

class PostRead(PostBase):
    id: int
    user_id: int

    class Config:
        orm_mode = True

class UserBase(BaseModel):
    email: EmailStr
    name: Optional[str] = None

class UserCreate(UserBase):
    password: str  # example: you might hash this before saving

class UserRead(UserBase):
    id: int
    posts: List[PostRead] = []

    class Config:
        orm_mode = True
