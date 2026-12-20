
from bson import ObjectId
from pymongo import ReturnDocument

from app.database.connection import product_collection
from app.models.product import create_product_document
from app.schemas.product import ProductCreate, ProductUpdate
from datetime import datetime, timezone

# Convert MongoDB document into API response format
def serialize_product(product):

    if product is None:
        return None

    product["id"] = str(product.pop("_id"))

    return product


# 1. CREATE PRODUCT
def create_product(product_data: ProductCreate):

    product = create_product_document(product_data)

    result = product_collection.insert_one(product)

    created_product = product_collection.find_one(
        {"_id": result.inserted_id}
    )

    return serialize_product(created_product)


# 2. GET ALL PRODUCTS
def get_all_products():

    products = product_collection.find()

    return [
        serialize_product(product)
        for product in products
    ]


# 3. GET PRODUCT BY ID
def get_product_by_id(product_id: str):

    if not ObjectId.is_valid(product_id):
        return None

    product = product_collection.find_one(
        {"_id": ObjectId(product_id)}
    )

    return serialize_product(product)


# 4. UPDATE PRODUCT
def update_product(product_id: str, product_data: ProductUpdate):

    if not ObjectId.is_valid(product_id):
        return None

    update_data = product_data.model_dump()

    update_data["updated_at"] = datetime.now(timezone.utc)

    product = product_collection.find_one_and_update(
        {"_id": ObjectId(product_id)},
        {"$set": update_data},
        return_document=ReturnDocument.AFTER
    )

    return serialize_product(product)


# 5. DELETE PRODUCT
def delete_product(product_id: str):

    if not ObjectId.is_valid(product_id):
        return False

    result = product_collection.delete_one(
        {"_id": ObjectId(product_id)}
    )

    return result.deleted_count > 0


# 6. CHECK PRODUCT AVAILABILITY
def check_product_availability(product_id: str):

    if not ObjectId.is_valid(product_id):
        return None

    product = product_collection.find_one(
        {"_id": ObjectId(product_id)}
    )

    if product is None:
        return None

    return {
        "product_id": str(product["_id"]),
        "product_name": product["product_name"],
        "available": product["quantity"] > 0,
        "available_quantity": product["quantity"]
    }


# 7. RESERVE PRODUCT STOCK
def reserve_product_stock(product_id: str, quantity: int):

    if not ObjectId.is_valid(product_id):
        return None

    product = product_collection.find_one_and_update(
        {
            "_id": ObjectId(product_id),
            "quantity": {"$gte": quantity}
        },
        {
            "$inc": {"quantity": -quantity}
        },
        return_document=ReturnDocument.AFTER
    )

    return serialize_product(product)


# 8. RESTORE PRODUCT STOCK
def release_product_stock(product_id: str, quantity: int):

    if not ObjectId.is_valid(product_id):
        return None

    product = product_collection.find_one_and_update(
        {"_id": ObjectId(product_id)},
        {"$inc": {"quantity": quantity}},
        return_document=ReturnDocument.AFTER
    )

    return serialize_product(product)
