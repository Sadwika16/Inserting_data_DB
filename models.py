from pydantic import BaseModel, EmailStr, Field
from typing import List

class OrderItem(BaseModel):
    product_name: str = Field(..., min_length=1)
    quantity: int = Field(..., ge=1)
    unit_price: float = Field(..., ge=0)

class OrderCreate(BaseModel):
    customer_name: str = Field(..., min_length=2)
    customer_email: EmailStr
    customer_phone: str = Field(..., min_length=5)
    delivery_address: str = Field(..., min_length=5)
    items: List[OrderItem]