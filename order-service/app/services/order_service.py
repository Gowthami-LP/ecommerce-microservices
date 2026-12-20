
from datetime import datetime, timezone

from bson import ObjectId
from pymongo import ReturnDocument, errors

from app.database.connection import order_collection
from app.models.order import create_order_document
from app.clients.product_client import (
    reserve_stock,
    release_stock
)
from app.schemas.order import OrderCreate


# Convert MongoDB document into API response
def serialize_order(order):

    if order is None:
        return None

    order["id"] = str(order.pop("_id"))

    return order


# 1. CREATE ORDER
def create_order(order_data: OrderCreate):

    # Reserve stock through Product Service
    product = reserve_stock(
        order_data.product_id,
        order_data.quantity
    )

    # Calculate product price
    product_price = product["price"]

    # Prepare order document
    order = create_order_document(
        customer_name=order_data.customer_name,
        product_id=order_data.product_id,
        product_name=product["product_name"],
        quantity=order_data.quantity,
        price=product_price
    )

    try:
        # Store order in MongoDB
        result = order_collection.insert_one(order)

        # Retrieve created order
        created_order = order_collection.find_one(
            {"_id": result.inserted_id}
        )

        return serialize_order(created_order)

    except errors.PyMongoError as error:

        # If order creation fails, restore reserved stock
        try:
            release_stock(
                order_data.product_id,
                order_data.quantity
            )
        except Exception as restore_error:
            raise RuntimeError(
                "Order creation failed and stock restoration "
                "also failed. Manual reconciliation is required."
            ) from restore_error

        raise RuntimeError(
            "Order creation failed. Reserved stock was restored."
        ) from error


# 2. GET ALL ORDERS
def get_all_orders():

    orders = order_collection.find()

    return [
        serialize_order(order)
        for order in orders
    ]


# 3. GET ORDER BY ID
def get_order_by_id(order_id: str):

    if not ObjectId.is_valid(order_id):
        return None

    order = order_collection.find_one(
        {"_id": ObjectId(order_id)}
    )

    return serialize_order(order)


# 4. CANCEL ORDER
def cancel_order(order_id: str):

    if not ObjectId.is_valid(order_id):
        return None

    # Atomically claim the cancellation operation
    order = order_collection.find_one_and_update(
        {
            "_id": ObjectId(order_id),
            "status": "CONFIRMED"
        },
        {
            "$set": {
                "status": "CANCELLING",
                "updated_at": datetime.now(timezone.utc)
            }
        },
        return_document=ReturnDocument.BEFORE
    )

    if order is None:
        return None

    # Restore the reserved product stock
    try:
        release_stock(
            order["product_id"],
            order["quantity"]
        )

    except Exception:
        # Allow another cancellation attempt
        order_collection.update_one(
            {
                "_id": ObjectId(order_id),
                "status": "CANCELLING"
            },
            {
                "$set": {
                    "status": "CONFIRMED",
                    "updated_at": datetime.now(timezone.utc)
                }
            }
        )

        raise

    # Mark order as cancelled
    updated_order = order_collection.find_one_and_update(
        {
            "_id": ObjectId(order_id),
            "status": "CANCELLING"
        },
        {
            "$set": {
                "status": "CANCELLED",
                "updated_at": datetime.now(timezone.utc)
            }
        },
        return_document=ReturnDocument.AFTER
    )

    return serialize_order(updated_order)
