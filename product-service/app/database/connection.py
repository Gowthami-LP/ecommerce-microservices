
# Import MongoClient to connect Python with MongoDB
from pymongo import MongoClient

# Import environment configuration
from dotenv import load_dotenv
import os

# Load environment variables from .env
load_dotenv()

# Read MongoDB connection URL
MONGODB_URL = os.getenv("MONGODB_URL")

# Read database name
DATABASE_NAME = os.getenv("DATABASE_NAME")

# Create MongoDB client
client = MongoClient(
    MONGODB_URL,
    serverSelectionTimeoutMS=5000
)

# Select database
database = client[DATABASE_NAME]

# Select products collection
product_collection = database["products"]


# Check MongoDB connection
def check_database_connection():
    client.admin.command("ping")
    print("MongoDB connected successfully!")
