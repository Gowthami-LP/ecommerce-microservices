
from fastapi import FastAPI

from app.database.connection import check_database_connection
from app.routes.order import router as order_router


# Create FastAPI application
app = FastAPI(
    title="Order Management Service",
    description="E-commerce Order Management API",
    version="1.0.0"
)


# Check database connection during startup
@app.on_event("startup")
def startup_event():

    check_database_connection()


# Register Order API routes
app.include_router(order_router)


# Root endpoint
@app.get("/")
def home():

    return {
        "message": "Order Management Service is running"
    }
