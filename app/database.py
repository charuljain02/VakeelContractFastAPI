
from pymongo import MongoClient
from config import MONGODB_URI

client = MongoClient(MONGODB_URI, serverSelectionTimeoutMS=5000)

db = client["vakeeldb"]

contracts_collection = db["contracts"]
analysis_collection = db["analysis"]

def init_db():
    contracts_collection.create_index("filename", unique=True)
    analysis_collection.create_index("contract_id")
