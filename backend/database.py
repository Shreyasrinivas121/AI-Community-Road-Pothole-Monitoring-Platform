from pymongo import MongoClient

MONGO_URL = "//your password"

client = MongoClient(MONGO_URL)

db = client["potholeDB"]

collection = db["detections"]

volunteers = db["detections.volunteers"]

success_stories = db["detections.success_stories"]

try:
    client.admin.command("ping")
    print("MongoDB Connected Successfully")

except Exception as e:
    print("MongoDBs Connection Error:")
    print(e)
    
print("Database Name:", db.name)
print("Collections:", db.list_collection_names())    