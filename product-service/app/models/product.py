
from datetime import datetime, timezone


# Define the default product document
def create_product_document(product_data):

    current_time = datetime.now(timezone.utc)

    return {
        "product_name": product_data.product_name,
        "description": product_data.description,
        "price": product_data.price,
        "quantity": product_data.quantity,
        "created_at": current_time,
        "updated_at": current_time
    }
