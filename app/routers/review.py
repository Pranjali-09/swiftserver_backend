from fastapi import APIRouter, Depends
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