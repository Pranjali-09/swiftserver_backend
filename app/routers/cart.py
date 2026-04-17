from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from app.db.session import get_db
from app.models.cart import Cart
from app.schemas.cart import CartCreate
from app.utils.dependencies import get_current_user

router = APIRouter(prefix="/cart", tags=["Cart"])

@router.post("/", status_code=status.HTTP_201_CREATED)
def add_to_cart(
    data: CartCreate,
    db: Session = Depends(get_db),
    user = Depends(get_current_user)
):
    """
    Add a specific menu item to the authenticated user's cart.
    """
    # Check if item is already in cart, update quantity if needed (Optional feature)
    existing_item = db.query(Cart).filter(Cart.user_id == user.id, Cart.menu_item_id == data.menu_item_id).first()
    
    if existing_item:
        existing_item.quantity += data.quantity
        db.commit()
        db.refresh(existing_item)
        return existing_item

    cart_item = Cart(
        user_id=user.id,
        menu_item_id=data.menu_item_id,
        quantity=data.quantity
    )

    db.add(cart_item)
    db.commit()
    db.refresh(cart_item)

    return cart_item


@router.get("/")
def view_cart(
    db: Session = Depends(get_db),
    user = Depends(get_current_user)
):
    #Retrieve all items in the authenticated user's cart.
    
    return db.query(Cart).filter(Cart.user_id == user.id).all()