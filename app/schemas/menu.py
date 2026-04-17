from pydantic import BaseModel

class MenuCreate(BaseModel):
    name: str
    description: str
    price: float
    restaurant_id: int