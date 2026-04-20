from pydantic import BaseModel, EmailStr
from enum import Enum

from app.models.user import UserRole

# We can reuse UserRole directly from models instead of duplicating it,
# but if needed standalone, it should match:
# class UserRole(str, Enum):
#     USER = "user"
#     OWNER = "owner"
#     ADMIN = "admin"

class UserCreate(BaseModel):
    name: str
    email: EmailStr
    password: str
    role: UserRole

class UserLogin(BaseModel):
    email: EmailStr
    password: str