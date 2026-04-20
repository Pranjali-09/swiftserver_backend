from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.db.session import get_db
from app.models.cart import Cart
from app.models.order import Order
from app.models.order_item import OrderItem
from app.utils.dependencies import get_current_user
from app.utils.dependencies import require_owner

router = APIRouter(prefix="/orders", tags=["Orders"])

@router.post("/")
def place_order(
    db: Session = Depends(get_db),
    user = Depends(get_current_user)
):

    cart_items = db.query(Cart).filter(Cart.user_id == user.id).all()

    if not cart_items:
        return {"message": "Cart is empty"}


    order = Order(user_id=user.id)
    db.add(order)
    db.commit()
    db.refresh(order)


    from app.models.menu import MenuItem
    
    for item in cart_items:
        # Fetch the menu item to capture its current price
        menu_item = db.query(MenuItem).filter(MenuItem.id == item.menu_item_id).first()
        item_price = menu_item.price if menu_item else 0.0

        order_item = OrderItem(
            order_id=order.id,
            menu_item_id=item.menu_item_id,
            quantity=item.quantity,
            price=item_price
        )
        db.add(order_item)


    db.query(Cart).filter(Cart.user_id == user.id).delete()
    db.commit()

    return {"message": "Order placed successfully", "order_id": order.id}

@router.get("/")
def order_history(
    skip: int = 0,
    limit: int = 20,
    db: Session = Depends(get_db),
    user = Depends(get_current_user)
):

    return db.query(Order).filter(Order.user_id == user.id).offset(skip).limit(limit).all()

@router.post("/{order_id}/pay")
def make_payment(
    order_id: int,
    method: str,
    db: Session = Depends(get_db),
    user = Depends(get_current_user)
):

    order = db.query(Order).filter(Order.id == order_id).first()

    if not order:
        return {"message": "Order not found"}


    if order.user_id != user.id:
        return {"message": "Not authorized to pay for this order"}

    order.payment_status = "paid"
    order.payment_method = method

    db.commit()

    return {
        "message": "Payment successful (simulated)",
        "order_id": order.id
    }

@router.put("/{order_id}/status")
async def update_order_status(
    order_id: int,
    status: str,
    db: Session = Depends(get_db),
    user = Depends(require_owner)
):

    order = db.query(Order).filter(Order.id == order_id).first()

    if not order:
        return {"message": "Order not found"}

    order.status = status
    db.commit()


    from app.main import manager
    
    await manager.send_personal_message({
        "order_id": order.id,
        "status": status
    }, order.user_id)

    return {"message": "Order status updated successfully"}
