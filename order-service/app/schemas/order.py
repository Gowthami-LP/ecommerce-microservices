
from pydantic import BaseModel, Field


# Schema for creating an order
class OrderCreate(BaseModel):

    customer_name: str = Field(
        min_length=2,
        max_length=100
    )

    product_id: str = Field(
        min_length=24,
        max_length=24
    )

    quantity: int = Field(
        gt=0
    )
