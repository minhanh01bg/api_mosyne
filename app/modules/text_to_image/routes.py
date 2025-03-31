from fastapi import APIRouter, status, Depends
from modules.text_to_image import schemas
from modules.text_to_image import service

text2imge = APIRouter()


@text2imge.post('/text_to_image', status_code=status.HTTP_201_CREATED, response_model=schemas.TextToImageResponse)
async def text_to_image(data: schemas.TextToImage):
    image = await service.text_to_image_service(data)
    return {"image": image}
