from app.core.database import get_mongo_db

class UserRepository:

    def __init__(self):
        self.db = get_mongo_db().users  # coleção 'users'

    async def create_user(self, user_data: dict):
        result = await self.db.insert_one(user_data)
        return str(result.inserted_id)

    async def find_by_email(self, email: str):
        return await self.db.find_one({"email": email})

    async def find_by_id(self, user_id: str):
        from bson import ObjectId
        return await self.db.find_one({"_id": ObjectId(user_id)})
