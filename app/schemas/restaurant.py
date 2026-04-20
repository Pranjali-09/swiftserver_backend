from pydantic import BaseModel
from typing import Optional

class RestaurantCreate(BaseModel):
    name: str
    location: str
    latitude: Optional[float] = None
    longitude: Optional[float] = None
    is_veg_only: bool = False