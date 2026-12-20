
from fastapi import APIRouter, HTTPException, status
from bson import ObjectId

from app.schemas.product import ProductCreate, ProductUpdate, StockRequest
from app.services import product_service


router = APIRouter(
    prefix="/products",
    tags=["Product Management"]
)


# 1. CREATE PRODUCT
@router.post("/", status_code=status.HTTP_201_CREATED)
def create_product(product: ProductCreate):

    return product_service.create_product(product)


# 2. GET ALL PRODUCTS
@router.get("/")
def get_products():

    return product_service.get_all_products()


# 3. GET PRODUCT BY ID
@router.get("/{product_id}")
def get_product(product_id: str):

    if not ObjectId.is_valid(product_id):
        raise HTTPException(400, "Invalid product ID")

    product = product_service.get_product_by_id(product_id)

    if product is None:
        raise HTTPException(404, "Product not found")

    return product


# 4. UPDATE PRODUCT
@router.put("/{product_id}")
def update_product(product_id: str, product: ProductUpdate):

    if not ObjectId.is_valid(product_id):
        raise HTTPException(400, "Invalid product ID")

    updated_product = product_service.update_product(
        product_id, product
    )

    if updated_product is None:
        raise HTTPException(404, "Product not found")

    return updated_product


# 5. DELETE PRODUCT
@router.delete("/{product_id}")
def delete_product(product_id: str):

    if not ObjectId.is_valid(product_id):
        raise HTTPException(400, "Invalid product ID")

    deleted = product_service.delete_product(product_id)

    if not deleted:
        raise HTTPException(404, "Product not found")

    return {
        "message": "Product deleted successfully"
    }


# 6. CHECK PRODUCT AVAILABILITY
@router.get("/{product_id}/availability")
def check_availability(product_id: str):

    if not ObjectId.is_valid(product_id):
        raise HTTPException(400, "Invalid product ID")

    result = product_service.check_product_availability(
        product_id
    )

    if result is None:
        raise HTTPException(404, "Product not found")

    return result


# 7. RESERVE PRODUCT STOCK
@router.post("/{product_id}/reserve")
def reserve_stock(product_id: str, request: StockRequest):

    if not ObjectId.is_valid(product_id):
        raise HTTPException(400, "Invalid product ID")

    product = product_service.reserve_product_stock(
        product_id,
        request.quantity
    )

    if product is None:
        raise HTTPException(
            409,
            "Product not found or insufficient stock"
        )

    return {
        "message": "Stock reserved successfully",
        "product": product
    }


# 8. RESTORE PRODUCT STOCK
@router.post("/{product_id}/release")
def release_stock(product_id: str, request: StockRequest):

    if not ObjectId.is_valid(product_id):
        raise HTTPException(400, "Invalid product ID")

    product = product_service.release_product_stock(
        product_id,
        request.quantity
    )

    if product is None:
        raise HTTPException(404, "Product not found")

    return {
        "message": "Stock restored successfully",
        "product": product
    }
