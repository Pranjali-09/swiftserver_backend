from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.db.session import get_db
from app.models.restaurant import Restaurant
from app.schemas.restaurant import RestaurantCreate
from app.utils.dependencies import require_owner

router = APIRouter(prefix="/restaurant", tags=["Restaurant"])

@router.post("/", response_model=None)
def create_restaurant(
    data: RestaurantCreate,
    db: Session = Depends(get_db),
    user = Depends(require_owner)
):
    """
    Create a new restaurant.
    Only users with the 'restaurant_owner' role can perform this action.
    """
    restaurant = Restaurant(
        name=data.name,
        location=data.location,
        owner_id=user.id
    )

    db.add(restaurant)
    db.commit()
    db.refresh(restaurant)

    return restaurant


@router.get("/")
def get_restaurants(db: Session = Depends(get_db)):
    """
    Fetch a list of all available restaurants.
    This endpoint is public and does not require authentication.
    """
    return db.query(Restaurant).all()

from app.core.redis import redis_client
import json

@router.get("/")
def get_restaurants(db: Session = Depends(get_db)):

    cached = redis_client.get("restaurants")

    if cached:
        return json.loads(cached)

    data = db.query(Restaurant).all()

    result = [r.__dict__ for r in data]

    redis_client.set("restaurants", json.dumps(result), ex=60)

    return result