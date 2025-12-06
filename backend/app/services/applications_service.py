from app.repositories.applications_repository import ApplicationRepository


class ApplicationService:

    @staticmethod
    async def create(data):
        return await ApplicationRepository.create(data.model_dump())

    @staticmethod
    async def list(user_id: str = None, job_id: str = None):
        filters = {}

        if user_id:
            filters["user_id"] = user_id
        if job_id:
            filters["job_id"] = job_id

        return await ApplicationRepository.list(filters)

    @staticmethod
    async def delete(application_id: str):
        return await ApplicationRepository.delete(application_id)
