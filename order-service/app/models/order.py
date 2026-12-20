
from datetime import datetime, timezone


# Create order document for MongoDB
def create_order_document(
    customer_name,
    product_id,
    product_name,
    quantity,
    price
):

    current_time = datetime.now(timezone.utc)

    return {
        "customer_name": customer_name,
        "product_id": product_id,
        "product_name": product_name,
        "quantity": quantity,
        "unit_price": price,
        "total_amount": price * quantity,
        "status": "CONFIRMED",
        "created_at": current_time,
        "updated_at": current_time
    }
