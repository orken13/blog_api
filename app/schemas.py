from pydantic import BaseModel
from typing import Optional, List
from datetime import datetime

# ── Auth ─────────────────────────────────────────

class UserCreate(BaseModel):
    name: str
    email: str
    password: str

class UserLogin(BaseModel):
    email: str
    password: str

class UserResponse(BaseModel):
    id: int
    name: str
    email: str

    class Config:
        from_attributes = True

# ── Comments ─────────────────────────────────────

class CommentCreate(BaseModel):
    content: str

class CommentResponse(BaseModel):
    id: int
    content: str
    created_at: datetime
    author: UserResponse

    class Config:
        from_attributes = True

# ── Posts ─────────────────────────────────────────

class PostCreate(BaseModel):
    title: str
    content: str
    category: str

class PostUpdate(BaseModel):
    title: Optional[str] = None
    content: Optional[str] = None
    category: Optional[str] = None

class PostResponse(BaseModel):
    id: int
    title: str
    content: str
    category: str
    created_at: datetime
    author: UserResponse
    comments: List[CommentResponse] = []

    class Config:
        from_attributes = True

class PostListResponse(BaseModel):
    id: int
    title: str
    category: str
    created_at: datetime
    author: UserResponse

    class Config:
        from_attributes = True