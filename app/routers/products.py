from fastapi import APIRouter,Depends
from app.dependencies import get_current_user
router=APIRouter()

@router.get("/products")
def get_products(user=Depends(get_current_user)):
    return {
        "message": "All products",
        "user":user
    }

@router.get("/products/{product_id}")
def get_products_id(product_id:int):
    return {
        "product_id":product_id
    }

@router.post("/products")
def create_product():
    return {
        "message":"product created"
    }