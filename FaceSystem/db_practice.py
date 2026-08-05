from pymongo import MongoClient 


client = MongoClient('localhost', 27017)

db = client["test_db"] 

collection = db["test_collection"]

DOCUMENT = {
    "name": "Jo Doe",
    "age": 32,
    "city": "Nen York"
}
 
res = collection.insert_one(DOCUMENT)

print(res.inserted_id)