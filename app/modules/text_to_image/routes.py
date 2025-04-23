from fastapi import APIRouter, status, Depends
from modules.text_to_image import schemas
from modules.text_to_image import service
from auth.utils import check_permanent_token
text2imge = APIRouter()


@text2imge.post('/text_to_image', status_code=status.HTTP_201_CREATED, response_model=schemas.TextToImageResponse)
async def text_to_image(
    data: schemas.TextToImage,
    check = Depends(check_permanent_token)
):
    image = await service.text_to_image_service(data)
    return {"image": image}

@text2imge.post('/generate_image', status_code=status.HTTP_201_CREATED, response_model=schemas.GenerateImageReponse)
async def generate_image(
    data: schemas.Generate_image,
    # check = Depends(check_permanent_token)
):
    image = await service.generate_image_service(data)
    return {"image": image}