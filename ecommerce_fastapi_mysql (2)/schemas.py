from pydantic import BaseModel, EmailStr
from typing import Optional, List
from decimal import Decimal

class CustomerCreate(BaseModel):
    email: EmailStr
    first_name: str
    last_name: str
    phone: Optional[str]

class Customer(BaseModel):
    id: int
    email: EmailStr
    first_name: str
    last_name: str
    phone: Optional[str]

    class Config:
        orm_mode = True

class ProductCreate(BaseModel):
    sku: str
    name: str
    description: Optional[str]
    price: Decimal
    stock: int
    category_id: Optional[int]

class Product(BaseModel):
    id: int
    sku: str
    name: str
    description: Optional[str]
    price: Decimal
    stock: int
    category_id: Optional[int]

    class Config:
        orm_mode = True
