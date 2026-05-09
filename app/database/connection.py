from pymongo import MongoClient
from dotenv import load_dotenv
import os

load_dotenv()

class MongoDBConnection:
    _client = None
    _db = None

    @classmethod
    def get_db(cls):
        if cls._db is None:
            mongo_uri = os.getenv("MONGO_URI", "mongodb://localhost:27017")
            db_name = os.getenv("DB_NAME", "service_platform")
            cls._client = MongoClient(mongo_uri)
            cls._db = cls._client[db_name]
        return cls._db

    @classmethod
    def close_connection(cls):
        if cls._client:
            cls._client.close()
            cls._client = None
            cls._db = None