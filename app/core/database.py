from typing import Optional
from motor.motor_asyncio import AsyncIOMotorClient
import os

MONGODB_URL = os.getenv("MONGODB_URL","")
DATABASE_NAME = os.getenv("DATABASE_NAME","")

client: Optional[AsyncIOMotorClient] = None
database = None


def connect_to_mongo():
    global client, database
    client = AsyncIOMotorClient(MONGODB_URL)
    database = client[DATABASE_NAME]
    print("MongoDB connected")


def close_mongo_connection():
    global client
    if client:
        client.close()
        print("MongoDB connection closed")
