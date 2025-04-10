from fastapi import APIRouter, status, Depends
from modules.fill_anything import schemas, service
from auth.utils import check_permanent_token
fillAnything = APIRouter()


@fillAnything.post('/fill_anything', status_code=status.HTTP_200_OK)
async def fill_anything(
    data: schemas.FillAnythingSchemas,
    check = Depends(check_permanent_token)
):
    image = await service.fill_anything_service(data)
    return {"image": image}
