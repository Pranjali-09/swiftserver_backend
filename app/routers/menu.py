from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from app.db.session import get_db
from app.models.menu import MenuItem
from app.schemas.menu import MenuCreate
from app.utils.dependencies import require_owner

router = APIRouter(prefix="/menu", tags=["Menu"])

@router.post("/", status_code=status.HTTP_201_CREATED)
def add_item(
    data: MenuCreate,
    db: Session = Depends(get_db),
    user = Depends(require_owner)
):
    """
    Add a new food item to the menu.
    Only users with the 'restaurant_owner' role can perform this action.
    """
    item = MenuItem(**data.model_dump() if hasattr(data, "model_dump") else data.dict())

    db.add(item)
    db.commit()
    db.refresh(item)

    return item


@router.get("/{restaurant_id}")
def get_menu(restaurant_id: int, db: Session = Depends(get_db)):
    """
    Fetch the menu for a specific restaurant.
    This endpoint is public and does not require authentication.
    """
    menu_items = db.query(MenuItem).filter(MenuItem.restaurant_id == restaurant_id).all()
    if not menu_items:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="No menu items found for this restaurant")
    
    return menu_items