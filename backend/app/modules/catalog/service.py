from sqlalchemy.orm import Session
from typing import List, Optional
from ...models.product import Product, Category
from ...schemas.product import ProductCreate, CategoryCreate


class CatalogService:
    def __init__(self, db: Session):
        self.db = db

    def get_products(
            self,
            skip: int = 0,
            limit: int = 100,
            category_id: Optional[int] = None
    ) -> List[Product]:
        query = self.db.query(Product).filter(Product.is_active == True)

        if category_id:
            query = query.filter(Product.category_id == category_id)

        return query.offset(skip).limit(limit).all()

    def get_product(self, product_id: int) -> Optional[Product]:
        return self.db.query(Product).filter(Product.id == product_id).first()

    def create_product(self, product_data: ProductCreate) -> Product:
        db_product = Product(**product_data.dict())
        self.db.add(db_product)
        self.db.commit()
        self.db.refresh(db_product)
        return db_product

    def get_categories(self) -> List[Category]:
        return self.db.query(Category).all()

    def create_category(self, category_data: CategoryCreate) -> Category:
        db_category = Category(**category_data.dict())
        self.db.add(db_category)
        self.db.commit()
        self.db.refresh(db_category)
        return db_category