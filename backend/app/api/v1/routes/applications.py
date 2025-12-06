from fastapi import APIRouter, HTTPException
from app.schemas.application_schema import ApplicationCreate, ApplicationResponse
from app.services.applications_service import ApplicationService

router = APIRouter(prefix="/applications", tags=["Applications"])


@router.post("/", response_model=ApplicationResponse)
async def create_application(body: ApplicationCreate):
    created = await ApplicationService.create(body)
    return ApplicationResponse(**created)


@router.get("/")
async def list_applications(user_id: str = None, job_id: str = None):
    return await ApplicationService.list(user_id, job_id)


@router.delete("/{application_id}")
async def delete_application(application_id: str):
    result = await ApplicationService.delete(application_id)

    if result.deleted_count == 0:
        raise HTTPException(status_code=404, detail="Application not found")

    return {"message": "Application deleted successfully"}
