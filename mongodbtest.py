from pymongo import MongoClient
from datetime import datetime
def test_mongo_connection():
    try:
        client = MongoClient("mongodb://localhost:27017/")
        db = client["CrimeRecordDB"]
        investigations = db["investigations"]
        # Insert a test document
        test_doc = {
            "fir_id": 1,
            "notes": "Test connection",
            "status": "Under Investigation",
            "lastUpdated": datetime.utcnow() }
        result = investigations.insert_one(test_doc)
        print("Inserted document ID:", result.inserted_id)
        # Fetch the last inserted document
        last_doc = investigations.find_one(sort=[("_id", -1)])
        print("Last document in MongoDB:", last_doc)
        print("MongoDB connection successful!")
    except Exception as e:
        print("Error connecting to MongoDB:", e)
test_mongo_connection()
