# controllers/supplier_controller.py
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List
from schemas.supplier_schema import Supplier, SupplierCreate
from services import supplier_service
from database import get_db

router = APIRouter()

@router.post("/", response_model=Supplier)
def create_supplier_endpoint(supplier: SupplierCreate, db: Session = Depends(get_db)):
    return supplier_service.create_supplier(db=db, supplier=supplier)

@router.get("/", response_model=List[Supplier])
def read_suppliers(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    return supplier_service.get_suppliers(db=db, skip=skip, limit=limit)

@router.get("/{supplier_id}", response_model=Supplier)
def read_supplier(supplier_id: int, db: Session = Depends(get_db)):
    supplier = supplier_service.get_supplier(db=db, supplier_id=supplier_id)
    if supplier is None:
        raise HTTPException(status_code=404, detail="Supplier not found")
    return supplier

@router.delete("/{supplier_id}", response_model=Supplier)
def delete_supplier(supplier_id: int, db: Session = Depends(get_db)):
    deleted = supplier_service.delete_supplier(db=db, supplier_id=supplier_id)
    if deleted is None:
        raise HTTPException(status_code=404, detail="Supplier not found")
    return deleted
