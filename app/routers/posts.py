from fastapi import APIRouter, HTTPException, Depends
from sqlalchemy.orm import Session
from typing import Optional
from app.database import get_db
from app.models import Post
from app.schemas import PostCreate, PostUpdate, PostResponse, PostListResponse
from app.auth import get_current_user
from app.models import User

router = APIRouter(prefix="/posts", tags=["posts"])

@router.get("/", response_model=list[PostListResponse])
def get_posts(category: Optional[str] = None, db: Session = Depends(get_db)):
    # Filter by category if provided
    query = db.query(Post)
    if category:
        query = query.filter(Post.category == category)
    return query.order_by(Post.created_at.desc()).all()

@router.get("/{post_id}", response_model=PostResponse)
def get_post(post_id: int, db: Session = Depends(get_db)):
    post = db.query(Post).filter(Post.id == post_id).first()
    if not post:
        raise HTTPException(status_code=404, detail="Post not found")
    return post

@router.post("/", response_model=PostResponse, status_code=201)
def create_post(
    data: PostCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    post = Post(
        title=data.title,
        content=data.content,
        category=data.category,
        user_id=current_user.id
    )
    db.add(post)
    db.commit()
    db.refresh(post)
    return post

@router.put("/{post_id}", response_model=PostResponse)
def update_post(
    post_id: int,
    data: PostUpdate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    post = db.query(Post).filter(Post.id == post_id).first()
    if not post:
        raise HTTPException(status_code=404, detail="Post not found")

    # Only author can update
    if post.user_id != current_user.id:
        raise HTTPException(status_code=403, detail="Not your post")

    if data.title:
        post.title = data.title
    if data.content:
        post.content = data.content
    if data.category:
        post.category = data.category

    db.commit()
    db.refresh(post)
    return post

@router.delete("/{post_id}")
def delete_post(
    post_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    post = db.query(Post).filter(Post.id == post_id).first()
    if not post:
        raise HTTPException(status_code=404, detail="Post not found")

    # Only author can delete
    if post.user_id != current_user.id:
        raise HTTPException(status_code=403, detail="Not your post")

    db.delete(post)
    db.commit()
    return {"message": f"Post {post_id} deleted"}