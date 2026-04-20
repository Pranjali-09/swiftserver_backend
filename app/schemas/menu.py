from pydantic import BaseModel
from typing import Optional

class MenuCreate(BaseModel):
    name: str
    description: str
    price: float
    image_url: Optional[str] = None
    is_veg: bool = False
    restaurant_id: int