
from fastapi import FastAPI

from app.database.connection import check_database_connection
from app.routes.product import router as product_router


# Create FastAPI application
app = FastAPI(
    title="Product Management Service",
    description="E-commerce Product Management API",
    version="1.0.0"
)


# Check MongoDB connection during startup
@app.on_event("startup")
def startup_event():

    check_database_connection()


# Register Product API routes
app.include_router(product_router)


# Root endpoint
@app.get("/")
def home():

    return {
        "message": "Product Management Service is running"
    }
