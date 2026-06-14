from database import collection

result = collection.insert_one({
    "test": "mongodb working"
})

print("Inserted:", result.inserted_id)