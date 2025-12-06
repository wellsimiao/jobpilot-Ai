from app.core.database import db
from bson import ObjectId


class JobRepository:

    @staticmethod
    async def create_job(job_data: dict):
        result = await db.jobs.insert_one(job_data)
        job_data["_id"] = str(result.inserted_id)
        return job_data

    @staticmethod
    async def get_job(job_id: str):
        return await db.jobs.find_one({"_id": ObjectId(job_id)})

    @staticmethod
    async def update_job(job_id: str, updates: dict):
        await db.jobs.update_one(
            {"_id": ObjectId(job_id)},
            {"$set": updates}
        )
        return await JobRepository.get_job(job_id)

    @staticmethod
    async def delete_job(job_id: str):
        return await db.jobs.delete_one({"_id": ObjectId(job_id)})

    @staticmethod
    async def list_jobs(filters: dict, skip: int, limit: int):
        cursor = db.jobs.find(filters).skip(skip).limit(limit)
        return await cursor.to_list(length=limit)

    @staticmethod
    async def count_jobs(filters: dict):
        return await db.jobs.count_documents(filters)



