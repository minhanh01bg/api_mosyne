from fastapi import APIRouter, status, Depends
from modules.background import schemas
from modules.background import service
from auth.utils import check_permanent_token
background = APIRouter()


@background.post('/remove_background', status_code=status.HTTP_200_OK)
async def remove_background(
    data: schemas.RemoveBackground,
    check = Depends(check_permanent_token)
):
    image = await service.remove_background_service(data)
    return {"image": image}


@background.post('/replace_background_prompt', status_code=status.HTTP_200_OK)
async def replace_background_prompt(
    data: schemas.ReplaceBackgroundPrompt,
    check = Depends(check_permanent_token)
):
    image = await service.replace_background_prompt_service(data)
    return {"image": image}


@background.post('/replace_background_image', status_code=status.HTTP_200_OK)
async def replace_background_image(
    data: schemas.ReplaceBackgroundImage,
    check = Depends(check_permanent_token)
):
    image = await service.replace_background_image_service(data)
    return {"image": image}


@background.post('/extend_image', status_code=status.HTTP_200_OK)
async def extend_image(
    data: schemas.ExtendImage,
    check = Depends(check_permanent_token)
):
    image = await service.extend_image(data)
    return {"image": image}


@background.post('/remove_background_v2', status_code=status.HTTP_200_OK)
async def remove_background_v2(
    data: schemas.RemoveBackgroundV2,
    check = Depends(check_permanent_token)
):
    result = await service.remove_background_v2_service(data)
    return result
