
from pydantic import BaseModel, Field


# Schema for creating a product
class ProductCreate(BaseModel):

    product_name: str = Field(
        min_length=2,
        max_length=100
    )

    description: str = Field(
        min_length=3,
        max_length=500
    )

    price: float = Field(
        gt=0
    )

    quantity: int = Field(
        ge=0
    )


# Schema for updating a product
class ProductUpdate(BaseModel):

    product_name: str = Field(
        min_length=2,
        max_length=100
    )

    description: str = Field(
        min_length=3,
        max_length=500
    )

    price: float = Field(
        gt=0
    )

    quantity: int = Field(
        ge=0
    )


# Schema for stock operations
class StockRequest(BaseModel):

    quantity: int = Field(
        gt=0
    )
