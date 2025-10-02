from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from ...database import get_db
from ...models.order import Order
from sqlalchemy import func

router = APIRouter()


@router.get("/dashboard")
def get_dashboard_analytics(db: Session = Depends(get_db)):
    total_orders = db.query(Order).count()
    total_revenue = db.query(func.sum(Order.total_amount)).scalar() or 0
    orders_today = db.query(Order).filter(
        func.date(Order.created_at) == func.current_date()
    ).count()

    return {
        "total_orders": total_orders,
        "total_revenue": total_revenue,
        "orders_today": orders_today
    }