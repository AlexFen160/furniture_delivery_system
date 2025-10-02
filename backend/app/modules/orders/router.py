from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import List

# Относительные импорты
from ...database import get_db
from ...schemas.order import Order, OrderCreate, OrderResponse
from .service import OrderService

router = APIRouter()

@router.get("/", response_model=List[OrderResponse])
def get_orders(
    skip: int = 0,
    limit: int = 100,
    status: str = None,
    db: Session = Depends(get_db)
):
    service = OrderService(db)
    return service.get_orders(skip=skip, limit=limit, status=status)

@router.get("/{order_id}", response_model=OrderResponse)
def get_order(order_id: int, db: Session = Depends(get_db)):
    service = OrderService(db)
    order = service.get_order(order_id)
    if not order:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Order not found"
        )
    return order

@router.post("/", response_model=OrderResponse)
def create_order(order: OrderCreate, db: Session = Depends(get_db)):
    service = OrderService(db)
    return service.create_order(order)

@router.put("/{order_id}/status/{status}")
def update_order_status(order_id: int, status: str, db: Session = Depends(get_db)):
    service = OrderService(db)
    return service.update_order_status(order_id, status)