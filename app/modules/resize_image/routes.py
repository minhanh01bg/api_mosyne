from fastapi import APIRouter, Depends
from modules.resize_image import schemas, service
from auth.utils import check_permanent_token

resize_image_router = APIRouter()


@resize_image_router.post('/resize_image', status_code=200)
async def resize_image(
    data: schemas.ResizeImageRequest,
    # check=Depends(check_permanent_token)
):
    return await service.resize_image_service(data)
