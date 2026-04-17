from sqlalchemy import Column, Integer, String, ForeignKey
from app.db.base import Base

class Restaurant(Base):
    __tablename__ = "restaurants"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String)
    location = Column(String)
    owner_id = Column(Integer, ForeignKey("users.id"))