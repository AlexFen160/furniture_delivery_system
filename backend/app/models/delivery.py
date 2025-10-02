from sqlalchemy import Column, Integer, String, Float, DateTime, ForeignKey, Boolean
from sqlalchemy.sql import func
from .base import Base


class Delivery(Base):
    __tablename__ = "deliveries"

    id = Column(Integer, primary_key=True, index=True)
    order_id = Column(Integer, ForeignKey("orders.id"))
    address = Column(String(500), nullable=False)
    cost = Column(Float, nullable=False)
    status = Column(String(50), default="pending")
    delivery_date = Column(DateTime)
    created_at = Column(DateTime(timezone=True), server_default=func.now())