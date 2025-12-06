from fastapi import APIRouter, HTTPException
from app.schemas.job_schema import JobCreate, JobUpdate, JobResponse
from app.services.jobs_service import JobService

router = APIRouter(prefix="/jobs", tags=["Jobs"])


@router.post("/", response_model=JobResponse)
async def create_job(job: JobCreate):
    result = await JobService.create(job)
    return JobResponse(**result)


@router.get("/")
async def list_jobs(
    company: str = None,
    title: str = None,
    location: str = None,
    skip: int = 0,
    limit: int = 10
):
    return await JobService.list(company, title, location, skip, limit)


@router.get("/{job_id}", response_model=JobResponse)
async def get_job(job_id: str):
    job = await JobService.get(job_id)
    if not job:
        raise HTTPException(status_code=404, detail="Job not found")
    return JobResponse(**job)


@router.put("/{job_id}", response_model=JobResponse)
async def update_job(job_id: str, updates: JobUpdate):
    job = await JobService.update(job_id, updates)
    if not job:
        raise HTTPException(status_code=404, detail="Job not found")
    return JobResponse(**job)


@router.delete("/{job_id}")
async def delete_job(job_id: str):
    result = await JobService.delete(job_id)
    if result.deleted_count == 0:
        raise HTTPException(status_code=404, detail="Job not found")
    return {"message": "Job deleted"}
