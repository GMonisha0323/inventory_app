# main.py
from fastapi import FastAPI
from database import engine, Base
from models import product_model, category_model, supplier_model
from controllers import product_controller, category_controller, supplier_controller

Base.metadata.create_all(bind=engine)

app = FastAPI(title="Inventory Management API")

app.include_router(product_controller.router, prefix="/products", tags=["products"])
app.include_router(category_controller.router, prefix="/categories", tags=["categories"])
app.include_router(supplier_controller.router, prefix="/suppliers", tags=["suppliers"])

