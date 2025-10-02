from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List
from ...database import get_db
from ...models.product import Product
from ...schemas.product import ProductResponse

router = APIRouter()

@router.get("/stock/", response_model=List[ProductResponse])
def get_stock_info(db: Session = Depends(get_db)):
    products = db.query(Product).filter(Product.is_active == True).all()
    return products

@router.get("/low-stock/", response_model=List[ProductResponse])
def get_low_stock_products(db: Session = Depends(get_db)):
    products = db.query(Product).filter(
        Product.is_active == True,
        Product.stock_quantity <= Product.min_stock_level
    ).all()
    return products