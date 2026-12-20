# E-commerce Microservices Backend

## Project Overview

This project is a backend-only E-commerce application built using **Python, FastAPI, and MongoDB**. It follows a microservices architecture with two independently running services:

1. **Product Management Service** – manages products, product details, and stock availability.
2. **Order Management Service** – manages customer orders and communicates with the Product Service to reserve or restore stock.

The services communicate through REST APIs using HTTPX.

## Technology Stack

- Python
- FastAPI
- MongoDB
- PyMongo
- HTTPX
- Pydantic
- Uvicorn
- Swagger UI

## Project Architecture

```text
                 Client / Swagger UI
                         |
              -----------------------
              |                     |
       Product Service        Order Service
         Port: 8001             Port: 8002
              |                     |
              |               HTTPX REST API
              |                     |
              |<--------------------|
              |
        MongoDB: product_db
              |
        products collection

                              MongoDB: order_db
                                    |
                              orders collection
```

## Project Structure

```text
ecommerce-microservices/
│
├── product-service/
│   ├── .venv/
│   ├── .env
│   ├── requirements.txt
│   └── app/
│       ├── database/
│       ├── models/
│       ├── schemas/
│       ├── routes/
│       ├── services/
│       └── main.py
│
├── order-service/
│   ├── .venv/
│   ├── .env
│   ├── requirements.txt
│   └── app/
│       ├── database/
│       ├── models/
│       ├── schemas/
│       ├── routes/
│       ├── services/
│       ├── clients/
│       └── main.py
│
├── .gitignore
└── README.md
```

## Features

### Product Management Service

- Create a new product.
- Retrieve all products.
- Retrieve a product by ID.
- Update product details.
- Delete a product.
- Check product availability.
- Reserve product stock.
- Restore product stock.

### Order Management Service

- Place a customer order.
- Retrieve all orders.
- Retrieve an order by ID.
- Cancel an order.
- Automatically retrieve product details from Product Service.
- Calculate the total order amount.
- Reserve product stock when an order is placed.
- Restore product stock when an order is cancelled.
- Reject orders when stock is unavailable.

## Database Design

The application uses two separate MongoDB databases.

| Service | Database | Collection |
|---|---|---|
| Product Service | `product_db` | `products` |
| Order Service | `order_db` | `orders` |

## Service Configuration

| Service | Port | Swagger URL |
|---|---:|---|
| Product Service | 8001 | http://127.0.0.1:8001/docs |
| Order Service | 8002 | http://127.0.0.1:8002/docs |

## Prerequisites

Install the following before running the application:

- Python 3.10 or above
- MongoDB Community Server
- Git
- VS Code (recommended)

## Installation and Execution

### 1. Clone the repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
cd ecommerce-microservices
```

### 2. Configure Product Service

Navigate to the Product Service:

```powershell
cd product-service
```

Create and activate a virtual environment:

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
```

Install dependencies:

```powershell
pip install -r requirements.txt
```

Configure the `product-service/.env` file:

```env
APP_NAME=Product Management Service
PORT=8001
MONGODB_URL=mongodb://localhost:27017
DATABASE_NAME=product_db
```

Run the service:

```powershell
uvicorn app.main:app --reload --port 8001
```

Swagger UI:

http://127.0.0.1:8001/docs

### 3. Configure Order Service

Open a second terminal and navigate to the Order Service:

```powershell
cd order-service
```

Create and activate a virtual environment:

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
```

Install dependencies:

```powershell
pip install -r requirements.txt
```

Configure the `order-service/.env` file:

```env
APP_NAME=Order Management Service
PORT=8002
MONGODB_URL=mongodb://localhost:27017
DATABASE_NAME=order_db
PRODUCT_SERVICE_URL=http://127.0.0.1:8001
```

Run the service:

```powershell
uvicorn app.main:app --reload --port 8002
```

Swagger UI:

http://127.0.0.1:8002/docs

## API Endpoints

### Product Management Service

| Method | Endpoint | Description |
|---|---|---|
| POST | `/products/` | Create a product |
| GET | `/products/` | Get all products |
| GET | `/products/{product_id}` | Get product by ID |
| PUT | `/products/{product_id}` | Update product |
| DELETE | `/products/{product_id}` | Delete product |
| GET | `/products/{product_id}/availability` | Check stock |
| POST | `/products/{product_id}/reserve` | Reserve stock |
| POST | `/products/{product_id}/release` | Restore stock |

### Order Management Service

| Method | Endpoint | Description |
|---|---|---|
| POST | `/orders/` | Place an order |
| GET | `/orders/` | Get all orders |
| GET | `/orders/{order_id}` | Get order by ID |
| PATCH | `/orders/{order_id}/cancel` | Cancel an order |

## Sample Order Request

**POST** `/orders/`

```json
{
  "customer_name": "Gowthami",
  "product_id": "PASTE_PRODUCT_ID_HERE",
  "quantity": 2
}
```

The Product Service provides the product name and price. The Order Service calculates the total amount and requests stock reservation.

## Order Workflow

1. Customer submits an order request.
2. Order Service receives and validates the request.
3. Order Service communicates with Product Service.
4. Product Service checks and reserves available stock.
5. Order Service calculates the total amount.
6. Order Service saves the order in MongoDB.
7. When an order is cancelled, the Order Service requests stock restoration.

## Testing

Use Swagger UI to test the APIs:

- Product Service: http://127.0.0.1:8001/docs
- Order Service: http://127.0.0.1:8002/docs

Create a product before placing an order. Use the product ID returned by Product Service in the order request.

## Important Notes

- Both services run independently on different ports.
- Each service uses a separate MongoDB database.
- Order Service communicates with Product Service through REST APIs.
- The application currently uses local MongoDB.
- The services must both be running for order placement and cancellation to work.
- Stock restoration across independent services requires additional idempotency and recovery mechanisms for production-grade reliability.

## Future Enhancements

- User authentication and authorization.
- Payment Management Service.
- Customer Management Service.
- Automated unit and integration testing.
- Docker and Docker Compose.
- CI/CD using GitHub Actions.
- Logging and monitoring.
- Production-grade distributed transaction and recovery mechanisms.

## Author

Developed as a Python backend microservices learning project.