from fastapi import APIRouter
router=APIRouter()

@router.get("/products")
def get_products():
    return {
        "message": "All products"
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