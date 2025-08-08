from pymongo import MongoClient
import os
from api.config import get_settings

settings = get_settings()

MONGO_URI = settings.mongodb_uri
client = MongoClient(MONGO_URI)
db = client["userstory_db"]
user_story_collection = db["user_stories"]
