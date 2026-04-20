from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from app.db.session import get_db
from app.models.review import Review
from app.schemas.review import ReviewCreate
from app.utils.dependencies import get_current_user

router = APIRouter(prefix="/reviews", tags=["Reviews"])

@router.post("/")
def add_review(
    data: ReviewCreate,
    db: Session = Depends(get_db),
    user = Depends(get_current_user)
):
    review = Review(
        user_id=user.id,
        restaurant_id=data.restaurant_id,
        rating=data.rating,
        comment=data.comment
    )

    db.add(review)
    db.commit()

    return {"message": "Review added"}

@router.get("/restaurant/{restaurant_id}")
def get_restaurant_reviews(
    restaurant_id: int,
    skip: int = 0,
    limit: int = 20,
    db: Session = Depends(get_db)
):
    reviews = db.query(Review).filter(Review.restaurant_id == restaurant_id).offset(skip).limit(limit).all()
    return reviews

from app.models.user import UserRole

@router.delete("/{review_id}")
def delete_review(
    review_id: int,
    db: Session = Depends(get_db),
    user = Depends(get_current_user)
):
    review = db.query(Review).filter(Review.id == review_id).first()
    if not review:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Review not found")
        
    if review.user_id != user.id and user.role != UserRole.ADMIN: # Basic auth for admin/user
        raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail="Not authorized")
        
    db.delete(review)
    db.commit()
    return {"message": "Review deleted"}