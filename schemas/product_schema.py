# schemas/product_schema.py
from pydantic import BaseModel, Field
from typing import Optional

class ProductBase(BaseModel):
    name: str = Field(..., example="iPhone 14")
    quantity: int = Field(..., ge=0, example=50)
    price: float = Field(..., ge=0, example=999.99)
    category_id: Optional[int] = None
    supplier_id: Optional[int] = None

class ProductCreate(ProductBase):
    pass

class ProductUpdate(BaseModel):
    name: Optional[str] = None
    quantity: Optional[int] = None
    price: Optional[float] = None
    category_id: Optional[int] = None
    supplier_id: Optional[int] = None

class Product(ProductBase):
    id: int
    created_at: Optional[str]

    class Config:
        orm_mode = True
