from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session

import models, schemas
from auth import get_current_user
from database import get_db

router = APIRouter()


# Create Blog
@router.post("/blogs", response_model=schemas.BlogCreateResponse)
def create_blog(
    blog: schemas.BlogCreate, 
    current_user: models.User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    new_blog = models.Blog(
        title=blog.title,
        content=blog.content,
        user_id=current_user.id
    )

    db.add(new_blog)
    db.commit()
    db.refresh(new_blog)

    return {
        "message": "Blog created successfully",
        "blog": new_blog
    }


# Get All Blogs
@router.get("/blogs", response_model=schemas.BlogPaginationResponse)
def get_all_blogs(
    db: Session = Depends(get_db), 
    current_user: models.User = Depends(get_current_user),
    page: int = Query(1, ge=1),
    limit: int = Query(5, ge=1, le=100),
    search: str = Query(default="")
):
    query = db.query(models.Blog).filter(
        models.Blog.user_id == current_user.id
    )

    if search:
        query = query.filter(
            models.Blog.title.ilike(f"%{search}%")
        )

    total = query.count()
    start = (page-1) * limit
    blogs = query.order_by(
        models.Blog.id.desc()
    ).offset(start).limit(limit).all()
    
    return {
        "data": blogs,
        "page": page,
        "limit": limit,
        "total": total
    }


# Get Blog by ID
@router.get("/blogs/{id}", response_model=schemas.BlogResponse)
def get_blog(id: int, db: Session = Depends(get_db)):
    blog = db.query(models.Blog).filter(
        models.Blog.id == id
    ).first()

    if not blog:
        raise HTTPException(status_code=404, detail="Blog not found")

    return blog


# Update Blog by ID
@router.put("/blogs/{id}", response_model=schemas.BlogResponse)
def update_blog(
    id: int, 
    blog: schemas.BlogUpdate, 
    db: Session = Depends(get_db),
    current_user: models.User = Depends(get_current_user)
):
    existing_blog = db.query(models.Blog).filter(
        models.Blog.id == id,
        models.Blog.user_id == current_user.id
    ).first()

    if not existing_blog:
        raise HTTPException(status_code=404, detail="Blog not found")

    existing_blog.title = blog.title
    existing_blog.content = blog.content

    db.commit()
    db.refresh(existing_blog)

    return existing_blog


# Delete Blog by ID
@router.delete("/blogs/{id}")
def delete_blog(
    id: int, 
    db: Session = Depends(get_db),
    current_user: models.User = Depends(get_current_user)
):
    blog = db.query(models.Blog).filter(
        models.Blog.id == id,
        models.Blog.user_id == current_user.id
    ).first()

    if not blog:
        raise HTTPException(status_code=404, detail="Blog not found")

    db.delete(blog)
    db.commit()

    return {"message": "Blog deleted successfully"}
