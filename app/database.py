from pymongo import MongoClient

client = MongoClient("YOUR_MONGODB_ATLAS_URL")
db = client["hackathon_db"]
