from fastapi import APIRouter, status, Depends
from modules.status import schemas
from modules.status import service
from auth.utils import check_permanent_token
status_router = APIRouter()

@status_router.post('/status', status_code=status.HTTP_200_OK)
async def status_enpoint(
    data: schemas.Status,
    check = Depends(check_permanent_token)
):
    result = await service.status_service(data)
    return result
