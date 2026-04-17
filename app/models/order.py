from sqlalchemy import Column, Integer, ForeignKey, String
from app.db.base import Base

# pending → confirmed → preparing → out_for_delivery → delivered
class Order(Base):
    __tablename__ = "orders"

    id = Column(Integer, primary_key=True)
    user_id = Column(Integer, ForeignKey("users.id"))
    status = Column(String, default="pending")  

    # pending / paid / failed
    payment_status = Column(String, default="pending") 

    # COD / UPI / CARD 
    payment_method = Column(String, default="COD")  