from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.db.session import get_db
from app.models.restaurant import Restaurant
from app.schemas.restaurant import RestaurantCreate
from app.utils.dependencies import require_owner
from app.core.redis import redis_client
import json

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
        latitude=data.latitude,
        longitude=data.longitude,
        is_veg_only=data.is_veg_only,
        owner_id=user.id
    )

    db.add(restaurant)
    db.commit()
    db.refresh(restaurant)

    # Invalidate cache when a new restaurant is added
    redis_client.delete("restaurants_all")

    return restaurant


@router.get("/")
def get_restaurants(skip: int = 0, limit: int = 20, db: Session = Depends(get_db)):
    """
    Fetch a list of all available restaurants with pagination.
    """
    cache_key = f"restaurants_{skip}_{limit}"
    cached = redis_client.get(cache_key)

    if cached:
        return json.loads(cached)

    data = db.query(Restaurant).offset(skip).limit(limit).all()

    # Convert mapping to dict for caching
    result = []
    for r in data:
        r_dict = {
            "id": r.id, "name": r.name, "location": r.location,
            "latitude": r.latitude, "longitude": r.longitude,
            "is_veg_only": r.is_veg_only, "owner_id": r.owner_id
        }
        result.append(r_dict)

    redis_client.set(cache_key, json.dumps(result), ex=300)

    return result