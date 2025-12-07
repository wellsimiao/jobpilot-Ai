from motor.motor_asyncio import AsyncIOMotorClient
from app.core.config import settings

client = AsyncIOMotorClient(settings.MONGO_URI)

# Nome do banco
db = client[settings.MONGO_DB_NAME]

# Coleções
users_collection = db["users"]
jobs_collection = db["jobs"]
applications_collection = db["applications"]

def get_mongo_db():
    return db


