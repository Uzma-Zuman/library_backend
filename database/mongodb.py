from pymongo import MongoClient
from dotenv import load_dotenv
import os

load_dotenv()

client = MongoClient(os.getenv("MONGO_URI"))

db = client[os.getenv("DB_NAME")]

books_collection = db["books"]
members_collection = db["members"]
issues_collection = db["issues"]