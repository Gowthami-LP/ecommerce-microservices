
import os
import httpx

from dotenv import load_dotenv


# Load environment variables
load_dotenv()

# Read Product Service URL
PRODUCT_SERVICE_URL = os.getenv(
    "PRODUCT_SERVICE_URL"
)


# Create a reusable HTTP client
def get_product_client():

    return httpx.Client(
        base_url=PRODUCT_SERVICE_URL,
        timeout=5.0
    )


# Reserve product stock
def reserve_stock(product_id: str, quantity: int):

    try:
        with get_product_client() as client:

            response = client.post(
                f"/products/{product_id}/reserve",
                json={"quantity": quantity}
            )

            response.raise_for_status()

            return response.json()["product"]

    except httpx.HTTPStatusError as error:

        if error.response.status_code == 409:
            raise ValueError(
                "Product not found or insufficient stock"
            ) from error

        if error.response.status_code == 404:
            raise ValueError(
                "Product not found"
            ) from error

        raise RuntimeError(
            "Product Service returned an error"
        ) from error

    except httpx.RequestError as error:

        raise ConnectionError(
            "Unable to connect to Product Management Service"
        ) from error


# Restore product stock
def release_stock(product_id: str, quantity: int):

    try:
        with get_product_client() as client:

            response = client.post(
                f"/products/{product_id}/release",
                json={"quantity": quantity}
            )

            response.raise_for_status()

            return response.json()["product"]

    except httpx.HTTPStatusError as error:

        raise RuntimeError(
            "Unable to restore product stock"
        ) from error

    except httpx.RequestError as error:

        raise ConnectionError(
            "Product Service is unavailable"
        ) from error
