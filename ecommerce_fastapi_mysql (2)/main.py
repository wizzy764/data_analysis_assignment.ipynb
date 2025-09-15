from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session
import models, crud, schemas
from database import SessionLocal, engine, Base
from typing import List
from sqlalchemy.exc import IntegrityError

# Create all tables (only for quick demo; in production use migrations)
Base.metadata.create_all(bind=engine)

app = FastAPI(title="E-commerce Sample API")

# Dependency to get DB session
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

# Customers endpoints
@app.post("/customers/", response_model=schemas.Customer)
def create_customer(customer: schemas.CustomerCreate, db: Session = Depends(get_db)):
    try:
        return crud.create_customer(db, customer)
    except IntegrityError as e:
        db.rollback()
        raise HTTPException(status_code=400, detail="Email already exists or integrity error.")

@app.get("/customers/", response_model=List[schemas.Customer])
def list_customers(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    return crud.get_customers(db, skip=skip, limit=limit)

@app.get("/customers/{customer_id}", response_model=schemas.Customer)
def get_customer(customer_id: int, db: Session = Depends(get_db)):
    db_c = crud.get_customer(db, customer_id)
    if not db_c:
        raise HTTPException(status_code=404, detail="Customer not found")
    return db_c

@app.delete("/customers/{customer_id}", status_code=204)
def delete_customer(customer_id: int, db: Session = Depends(get_db)):
    ok = crud.delete_customer(db, customer_id)
    if not ok:
        raise HTTPException(status_code=404, detail="Customer not found")
    return None

# Products endpoints
@app.post("/products/", response_model=schemas.Product)
def create_product(product: schemas.ProductCreate, db: Session = Depends(get_db)):
    try:
        return crud.create_product(db, product)
    except IntegrityError:
        db.rollback()
        raise HTTPException(status_code=400, detail="Product SKU already exists or integrity error.")

@app.get("/products/", response_model=List[schemas.Product])
def list_products(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    return crud.get_products(db, skip=skip, limit=limit)

@app.get("/products/{product_id}", response_model=schemas.Product)
def get_product(product_id: int, db: Session = Depends(get_db)):
    p = crud.get_product(db, product_id)
    if not p:
        raise HTTPException(status_code=404, detail="Product not found")
    return p

@app.patch("/products/{product_id}/stock", response_model=schemas.Product)
def update_stock(product_id: int, new_stock: int, db: Session = Depends(get_db)):
    p = crud.update_product_stock(db, product_id, new_stock)
    if not p:
        raise HTTPException(status_code=404, detail="Product not found")
    return p
