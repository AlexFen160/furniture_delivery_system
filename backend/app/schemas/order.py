from pydantic import BaseModel
from typing import Optional, List
from datetime import datetime
from .product import ProductResponse


class OrderItemBase(BaseModel):
    product_id: int
    quantity: int
    price: float


class OrderItemCreate(OrderItemBase):
    pass


class OrderItem(OrderItemBase):
    id: int
    product: Optional[ProductResponse] = None

    class Config:
        from_attributes = True

class Order(BaseModel):
    customer_name: str
    customer_phone: str
    customer_email: Optional[str] = None
    delivery_address: str
    total_amount: float
    delivery_cost: float = 0
    notes: Optional[str] = None


class OrderCreate(Order):
    items: List[OrderItemCreate]


class OrderResponse(Order):
    id: int
    order_number: str
    status: str
    created_at: datetime
    updated_at: Optional[datetime] = None

    class Config:
        from_attributes = True