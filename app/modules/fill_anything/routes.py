from fastapi import APIRouter, status, Depends
from modules.fill_anything import schemas, service

fillAnything = APIRouter()

@fillAnything.post('/fill_anything', status_code=status.HTTP_200_OK)
async def fill_anything(data: schemas.FillAnythingSchemas):
    image = await service.fill_anything_service(data)
    return  {"image": image}