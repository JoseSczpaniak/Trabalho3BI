from pydantic import BaseModel
from typing import List, Optional
from datetime import datetime

# Esquema para o usuário
class UserCreate(BaseModel):
    email: str
    password: str

class UserResponse(BaseModel):
    id: int
    email: str
    created_at: datetime

    class Config:
        orm_mode = True

# Esquema para o produto
class ProductCreate(BaseModel):
    name: str
    price: float
    description: Optional[str] = None

class ProductResponse(BaseModel):
    id: int
    name: str
    price: float
    description: Optional[str] = None
    user_id: int
    created_at: datetime

    class Config:
        orm_mode = True
