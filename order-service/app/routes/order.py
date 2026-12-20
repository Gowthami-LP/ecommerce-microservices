
from fastapi import APIRouter, HTTPException, status
from bson import ObjectId

from app.schemas.order import OrderCreate
from app.services import order_service


router = APIRouter(
    prefix="/orders",
    tags=["Order Management"]
)


# 1. CREATE ORDER
@router.post("/", status_code=status.HTTP_201_CREATED)
def create_order(order: OrderCreate):

    try:
        return order_service.create_order(order)

    except ValueError as error:
        raise HTTPException(
            status_code=409,
            detail=str(error)
        )

    except ConnectionError as error:
        raise HTTPException(
            status_code=503,
            detail=str(error)
        )

    except RuntimeError as error:
        raise HTTPException(
            status_code=500,
            detail=str(error)
        )


# 2. GET ALL ORDERS
@router.get("/")
def get_orders():

    return order_service.get_all_orders()


# 3. GET ORDER BY ID
@router.get("/{order_id}")
def get_order(order_id: str):

    if not ObjectId.is_valid(order_id):
        raise HTTPException(
            status_code=400,
            detail="Invalid order ID"
        )

    order = order_service.get_order_by_id(order_id)

    if order is None:
        raise HTTPException(
            status_code=404,
            detail="Order not found"
        )

    return order


# 4. CANCEL ORDER
@router.patch("/{order_id}/cancel")
def cancel_order(order_id: str):

    if not ObjectId.is_valid(order_id):
        raise HTTPException(
            status_code=400,
            detail="Invalid order ID"
        )

    try:
        order = order_service.cancel_order(order_id)

        if order is None:
            raise HTTPException(
                status_code=404,
                detail="Order not found or already cancelled"
            )

        return {
            "message": "Order cancelled successfully",
            "order": order
        }

    except ConnectionError as error:
        raise HTTPException(
            status_code=503,
            detail=str(error)
        )

    except RuntimeError as error:
        raise HTTPException(
            status_code=500,
            detail=str(error)
        )
