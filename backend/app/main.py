from fastapi import FastAPI
from sqlalchemy.orm import Session
from app.database import SessionLocal, engine, Base
from app.models import Product
import os

Base.metadata.create_all(bind=engine)

app = FastAPI()

@app.get("/")
def root():
    return {"message": "Sweet Shop Backend Running"}

@app.get("/products")
def get_products():
    db: Session = SessionLocal()
    return db.query(Product).all()
