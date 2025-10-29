
from fastapi import FastAPI, Depends
from typing import Union, List
from sqlalchemy.orm import Session
from backend.models import Product  # Pydantic model
import backend.database_models as database_models  # SQLAlchemy models
from backend.database import engine, SessionLocal, get_db
from fastapi.middleware.cors import CORSMiddleware  

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],  # Allow all origins
    # allow_credentials=True,
    allow_methods=["*"],  # Allow all methods
    # allow_headers=["*"],  # Allow all headers
)

# Create tables
database_models.Base.metadata.create_all(bind=engine)

@app.get("/")
def greet():
    return "Hello World"

# Initial product data
products_data = [
    Product(id=1, name="phone", description="smart phone", price=699.99, quantity=50),
    Product(id=2, name="laptop", description="gaming laptop", price=1299.99, quantity=30),
    Product(id=3, name="headphones", description="noise-cancelling headphones", price=199.99, quantity=100),
    Product(id=4, name="monitor", description="4K monitor", price=399.99, quantity=20),
]

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close() 

def init_db():
    db = SessionLocal()

    count =db.query(database_models.Product).count()
    if count >0:
        return
    try:
        # Check if products already exist
        existing = db.query(database_models.Product).first()
        if not existing:
            for product in products_data:
                db_product = database_models.Product(**product.model_dump())
                db.add(db_product)
            db.commit()
    finally:
        db.close()

init_db()

@app.get("/products")
def get_all_products(db: Session = Depends(get_db)):
    products = db.query(database_models.Product).all()
    return products

@app.get("/products/{id}")
def get_product_by_id(id: int, db: Session = Depends(get_db)):
    product = db.query(database_models.Product).filter(database_models.Product.id == id).first()
    if product:
        return product
    return {"error": "Product not found"}

@app.post("/products")
def add_product(new_product: Union[Product, List[Product]], db: Session = Depends(get_db)):
    if isinstance(new_product, list):  # bulk insert
        for product in new_product:
            db_product = database_models.Product(**product.model_dump())
            db.add(db_product)
        db.commit()
        return {"message": f"{len(new_product)} products added successfully"}
    else:  # single insert
        db_product = database_models.Product(**new_product.model_dump())
        db.add(db_product)
        db.commit()
        return {"message": "Product added successfully", "product": new_product}

@app.put("/products/{id}")
def update_product(id: int, product: Product, db: Session = Depends(get_db)):
    db_product = db.query(database_models.Product).filter(database_models.Product.id == id).first()
    if db_product:
        for key, value in product.model_dump().items():
            setattr(db_product, key, value)
        db.commit()
        db.refresh(db_product)
        return {"message": "Product updated successfully", "product": db_product}
    return {"error": "No product found"}

@app.delete("/products/{id}")
def delete_product(id: int, db: Session = Depends(get_db)):
    db_product = db.query(database_models.Product).filter(database_models.Product.id == id).first()
    if db_product:
        db.delete(db_product)
        db.commit()
        return {"message": "Product deleted successfully"}
    return {"error": "No product found"}