from app.repositories.jobs_repository import JobRepository


class JobService:

    @staticmethod
    async def create_job(data):
        return await JobRepository.create(data.dict())

    @staticmethod
    async def list_jobs(company, title, location, page, limit):
        return await JobRepository.list(company, title, location, page, limit)

    @staticmethod
    async def get_job(id):
        return await JobRepository.get_by_id(id)

    @staticmethod
    async def update_job(id, data):
        return await JobRepository.update(id, data.dict())

    @staticmethod
    async def delete_job(id):
        return await JobRepository.delete(id)
