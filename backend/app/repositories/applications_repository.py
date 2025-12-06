from app.core.database import db
from bson import ObjectId


class ApplicationRepository:

    @staticmethod
    async def create(data: dict):
        result = await db.applications.insert_one(data)
        data["_id"] = str(result.inserted_id)
        return data

    @staticmethod
    async def list(filters: dict):
        cursor = db.applications.find(filters)
        return await cursor.to_list(length=1000)

    @staticmethod
    async def get(application_id: str):
        return await db.applications.find_one({"_id": ObjectId(application_id)})

    @staticmethod
    async def delete(application_id: str):
        return await db.applications.delete_one({"_id": ObjectId(application_id)})
