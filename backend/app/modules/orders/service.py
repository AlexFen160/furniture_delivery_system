from sqlalchemy.orm import Session
from typing import List, Optional
from ...models.order import Order, OrderItem, OrderStatus
from ...models.product import Product
from ...schemas.order import OrderCreate, OrderItemCreate
from datetime import datetime
import random
import string


class OrderService:
    def __init__(self, db: Session):
        self.db = db

    def generate_order_number(self) -> str:
        date_part = datetime.now().strftime("%Y%m%d")
        random_part = ''.join(random.choices(string.digits, k=6))
        return f"ORD-{date_part}-{random_part}"

    def get_orders(
            self,
            skip: int = 0,
            limit: int = 100,
            status: Optional[str] = None
    ) -> List[Order]:
        query = self.db.query(Order)

        if status:
            query = query.filter(Order.status == OrderStatus(status))

        return query.order_by(Order.created_at.desc()).offset(skip).limit(limit).all()

    def get_order(self, order_id: int) -> Optional[Order]:
        return self.db.query(Order).filter(Order.id == order_id).first()

    def create_order(self, order_data: OrderCreate) -> Order:
        for item in order_data.items:
            product = self.db.query(Product).filter(Product.id == item.product_id).first()
            if not product or product.stock_quantity < item.quantity:
                raise ValueError(f"Недостаточно товара: {product.name if product else 'Unknown'}")

        db_order = Order(
            order_number=self.generate_order_number(),
            customer_name=order_data.customer_name,
            customer_phone=order_data.customer_phone,
            customer_email=order_data.customer_email,
            delivery_address=order_data.delivery_address,
            total_amount=order_data.total_amount,
            delivery_cost=order_data.delivery_cost,
            notes=order_data.notes
        )

        self.db.add(db_order)
        self.db.commit()
        self.db.refresh(db_order)

        for item in order_data.items:
            order_item = OrderItem(
                order_id=db_order.id,
                product_id=item.product_id,
                quantity=item.quantity,
                price=item.price
            )
            self.db.add(order_item)

            product = self.db.query(Product).filter(Product.id == item.product_id).first()
            product.stock_quantity -= item.quantity

        self.db.commit()
        self.db.refresh(db_order)
        return db_order

    def update_order_status(self, order_id: int, status: str) -> Order:
        db_order = self.get_order(order_id)
        if not db_order:
            raise ValueError("Order not found")

        db_order.status = OrderStatus(status)
        self.db.commit()
        self.db.refresh(db_order)
        return db_order