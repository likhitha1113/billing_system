from pymongo import MongoClient

client = MongoClient("mongodb://localhost:27017/")
db = client['billing_system']

items = [
    {"_id": 1, "name": "Laptop", "description": "Dell XPS 13", "price": 95000.00, "tax_rate": 18.0},
    {"_id": 2, "name": "Wireless Mouse", "description": "Logitech MX Master 3", "price": 4500.00, "tax_rate": 12.0},
    {"_id": 3, "name": "Office Chair", "description": "Ergonomic Mesh Chair", "price": 15000.00, "tax_rate": 5.0}
]

for item in items:
    if not db.items.find_one({"_id": item["_id"]}):
        db.items.insert_one(item)

print("Items inserted successfully!")
