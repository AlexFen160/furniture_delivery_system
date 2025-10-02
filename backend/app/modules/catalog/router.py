from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import List

# Относительные импорты
from ...database import get_db
from ...schemas.product import Product, ProductCreate, ProductResponse, Category, CategoryCreate
from .service import CatalogService

router = APIRouter()

@router.get("/products/", response_model=List[ProductResponse])
def get_products(
    skip: int = 0,
    limit: int = 100,
    category_id: int = None,
    db: Session = Depends(get_db)
):
    service = CatalogService(db)
    return service.get_products(skip=skip, limit=limit, category_id=category_id)

@router.get("/products/{product_id}", response_model=ProductResponse)
def get_product(product_id: int, db: Session = Depends(get_db)):
    service = CatalogService(db)
    product = service.get_product(product_id)
    if not product:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Product not found"
        )
    return product

@router.post("/products/", response_model=ProductResponse)
def create_product(product: ProductCreate, db: Session = Depends(get_db)):
    service = CatalogService(db)
    return service.create_product(product)

@router.get("/categories/", response_model=List[Category])
def get_categories(db: Session = Depends(get_db)):
    service = CatalogService(db)
    return service.get_categories()

@router.post("/categories/", response_model=Category)
def create_category(category: CategoryCreate, db: Session = Depends(get_db)):
    service = CatalogService(db)
    return service.create_category(category)