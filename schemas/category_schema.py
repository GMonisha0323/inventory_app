# schemas/category_schema.py
from pydantic import BaseModel, Field
from typing import Optional

class CategoryBase(BaseModel):
    name: str = Field(..., example="Electronics")
    description: Optional[str] = Field(None, example="Devices and gadgets")

class CategoryCreate(CategoryBase):
    pass

class Category(CategoryBase):
    id: int

    class Config:
        orm_mode = True
