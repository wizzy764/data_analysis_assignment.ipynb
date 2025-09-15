from sqlalchemy.orm import Session
from models import Customer, Product, Category, Order, OrderItem
from schemas import CustomerCreate, ProductCreate
from decimal import Decimal

# Customers CRUD
def get_customer(db: Session, customer_id: int):
    return db.query(Customer).filter(Customer.id == customer_id).first()

def get_customers(db: Session, skip: int = 0, limit: int = 100):
    return db.query(Customer).offset(skip).limit(limit).all()

def create_customer(db: Session, customer: CustomerCreate):
    db_customer = Customer(email=customer.email, first_name=customer.first_name, last_name=customer.last_name, phone=customer.phone)
    db.add(db_customer)
    db.commit()
    db.refresh(db_customer)
    return db_customer

def delete_customer(db: Session, customer_id: int):
    obj = get_customer(db, customer_id)
    if obj:
        db.delete(obj)
        db.commit()
        return True
    return False

# Products CRUD
def get_product(db: Session, product_id: int):
    return db.query(Product).filter(Product.id == product_id).first()

def get_products(db: Session, skip: int = 0, limit: int = 100):
    return db.query(Product).offset(skip).limit(limit).all()

def create_product(db: Session, product: ProductCreate):
    db_product = Product(sku=product.sku, name=product.name, description=product.description, price=product.price, stock=product.stock, category_id=product.category_id)
    db.add(db_product)
    db.commit()
    db.refresh(db_product)
    return db_product

def update_product_stock(db: Session, product_id: int, new_stock: int):
    prod = get_product(db, product_id)
    if prod:
        prod.stock = new_stock
        db.commit()
        db.refresh(prod)
    return prod
