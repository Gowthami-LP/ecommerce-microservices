
from pymongo import MongoClient
from dotenv import load_dotenv
import os

# Load environment variables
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

# Select Order database
database = client[DATABASE_NAME]

# Select orders collection
order_collection = database["orders"]


# Check database connection
def check_database_connection():

    client.admin.command("ping")

    print("Order MongoDB connected successfully!")
