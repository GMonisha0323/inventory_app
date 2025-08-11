# schemas/supplier_schema.py
from pydantic import BaseModel, Field
from typing import Optional

class SupplierBase(BaseModel):
    name: str = Field(..., example="ABC Suppliers")
    contact_info: Optional[str] = Field(None, example="abc@example.com")

class SupplierCreate(SupplierBase):
    pass

class Supplier(SupplierBase):
    id: int

    class Config:
        orm_mode = True

