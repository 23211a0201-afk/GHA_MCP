from pymongo import MongoClient

MONGO_URI = "mongodb+srv://akavya6393_db_user:6XHTAEkEYjIuFMSj@cluster0.lhztwow.mongodb.net/?appName=Cluster0"

client = MongoClient(MONGO_URI)

db = client["generator_health"]
collection = db["records"]