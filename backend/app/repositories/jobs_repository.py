from bson import ObjectId
from fastapi import HTTPException
from app.core.database import jobs_collection

def serialize(job):
    return {
        "id": str(job["_id"]),
        "title": job["title"],
        "company": job["company"],
        "location": job["location"],
        "description": job["description"],
        "salary": job.get("salary")
    }


class JobRepository:

    @staticmethod
    async def create(data: dict):
        result = await jobs_collection.insert_one(data)
        data["_id"] = result.inserted_id
        return serialize(data)

    @staticmethod
    async def list(company=None, title=None, location=None, page=1, limit=10):
        query = {}

        if company:
            query["company"] = {"$regex": company, "$options": "i"}

        if title:
            query["title"] = {"$regex": title, "$options": "i"}

        if location:
            query["location"] = {"$regex": location, "$options": "i"}

        skip = (page - 1) * limit

        cursor = jobs_collection.find(query).skip(skip).limit(limit)
        jobs = [serialize(doc) async for doc in cursor]

        total = await jobs_collection.count_documents(query)

        return {"page": page, "limit": limit, "total": total, "data": jobs}

    @staticmethod
    async def get_by_id(id: str):
        job = await jobs_collection.find_one({"_id": ObjectId(id)})
        if not job:
            raise HTTPException(404, "Job não encontrado")
        return serialize(job)

    @staticmethod
    async def update(id: str, data: dict):
        cleaned = {k: v for k, v in data.items() if v is not None}

        result = await jobs_collection.update_one(
            {"_id": ObjectId(id)},
            {"$set": cleaned}
        )

        if result.matched_count == 0:
            raise HTTPException(404, "Job não encontrado")

        updated = await jobs_collection.find_one({"_id": ObjectId(id)})
        return serialize(updated)

    @staticmethod
    async def delete(id: str):
        result = await jobs_collection.delete_one({"_id": ObjectId(id)})
        if result.deleted_count == 0:
            raise HTTPException(404, "Job não encontrado")
        return {"message": "Job deletado"}




