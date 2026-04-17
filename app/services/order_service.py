from app.models.order import Order

def create_order(db, user_id):
    order = Order(user_id=user_id)
    db.add(order)
    db.commit()
    db.refresh(order)
    return order