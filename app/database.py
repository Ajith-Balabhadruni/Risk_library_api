import os
from pymongo import MongoClient

MONGODB_URI = os.getenv("MONGODB_URI", "mongodb://localhost:27017")
MONGO_DB_NAME = os.getenv("MONGO_DB_NAME", "risk_library")

client = MongoClient(MONGODB_URI)
db = client[MONGO_DB_NAME]
risks_collection = db["risks"]
