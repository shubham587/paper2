from pydantic import BaseModel
from typing import Optional

class UserBase(BaseModel):
    username: str
    email: str

class UserCreate(UserBase):
    password: str
    phone_number: Optional[str] = None


class UserUpdate(BaseModel):
    username: Optional[str] = None
    phone_number: Optional[str] = None



class UserResponse(UserBase):
    id: int
    username: str
    email: str
    phone_number: Optional[str] = None
    balance: float
    created_at: str

