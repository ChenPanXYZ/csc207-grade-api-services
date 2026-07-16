from settings import MONGO_DB_CONNECTION_STRING, MONGO_DB_NAME
from pymongo import MongoClient
client = MongoClient(MONGO_DB_CONNECTION_STRING)
db = client[MONGO_DB_NAME]
USER = db['users']
GRADE = db['grades']
TEAM = db['teams']
