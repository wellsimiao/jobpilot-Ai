from app.repositories.jobs_repository import JobRepository


class JobService:

    @staticmethod
    async def create(data):
        job_dict = data.model_dump()
        return await JobRepository.create_job(job_dict)

    @staticmethod
    async def get(job_id: str):
        return await JobRepository.get_job(job_id)

    @staticmethod
    async def update(job_id: str, data):
        updates = {k: v for k, v in data.model_dump().items() if v is not None}
        return await JobRepository.update_job(job_id, updates)

    @staticmethod
    async def delete(job_id: str):
        return await JobRepository.delete_job(job_id)

    @staticmethod
    async def list(
        company: str = None,
        title: str = None,
        location: str = None,
        skip: int = 0,
        limit: int = 10
    ):
        filters = {}

        if company:
            filters["company"] = {"$regex": company, "$options": "i"}

        if title:
            filters["title"] = {"$regex": title, "$options": "i"}

        if location:
            filters["location"] = {"$regex": location, "$options": "i"}

        jobs = await JobRepository.list_jobs(filters, skip, limit)
        total = await JobRepository.count_jobs(filters)

        return {"total": total, "items": jobs}

