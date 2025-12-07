from fastapi import APIRouter, Request
from app.schemas.job_schema import JobCreateSchema, JobUpdateSchema
from app.services.jobs_service import JobService

router = APIRouter(prefix="/jobs", tags=["Jobs"])


# PUBLIC
@router.get("/")
async def list_jobs(
    company: str = None,
    title: str = None,
    location: str = None,
    page: int = 1,
    limit: int = 10
):
    return await JobService.list_jobs(company, title, location, page, limit)


@router.get("/{job_id}")
async def get_job(job_id: str):
    return await JobService.get_job(job_id)


# PRIVATE (JWT)
@router.post("/")
async def create_job(request: Request, data: JobCreateSchema):
    user = request.state.user  # JWT Middleware
    return await JobService.create_job(data)


@router.put("/{job_id}")
async def update_job(job_id: str, data: JobUpdateSchema, request: Request):
    user = request.state.user
    return await JobService.update_job(job_id, data)


@router.delete("/{job_id}")
async def delete_job(job_id: str, request: Request):
    user = request.state.user
    return await JobService.delete_job(job_id)
