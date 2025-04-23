from fastapi import APIRouter, status, HTTPException, Depends
from auth.utils import check_permanent_token
from modules.upscale.utils import blend_removed_into_restored
import requests
import io
from PIL import Image, ImageOps
from modules.upscale import schemas
import numpy as np
from modules.upscale import service
from aws.config import S3Client
from configs import configs
s3_client = S3Client()

upscale_router = APIRouter()


@upscale_router.post('/upscale', status_code=status.HTTP_200_OK)
async def upscale(
    data: schemas.UpscaleImage,
    check=Depends(check_permanent_token)
):
    return await service.upscale_image_service(data)


@upscale_router.post('/blend_image', status_code=status.HTTP_200_OK)
async def blend_image(
    data: schemas.BlendImage,
    check=Depends(check_permanent_token)

):
    response = requests.get(data.removed_image)
    image = Image.open(io.BytesIO(response.content))
    removed_image = ImageOps.exif_transpose(image).convert("RGB")

    response = requests.get(data.restored_image)
    image = Image.open(io.BytesIO(response.content))
    restored_image = ImageOps.exif_transpose(image).convert("RGB")

    response = requests.get(data.mask)
    image = Image.open(io.BytesIO(response.content))
    mask = ImageOps.exif_transpose(image).convert("L")

    blended = blend_removed_into_restored(restored_img=np.array(
        restored_image), removed_img=np.array(removed_image), mask=np.array(mask), alpha=data.alpha)

    blended_image = Image.fromarray(blended)
    s3_key_folder = f"{data.user_id}/blended_image"
    check, s3_key = s3_client.upload_image(Image.fromarray(
        blended_image), f"upscale_by_{data.user_id}_{data.alpha}.png", s3_key_folder)

    if not check:
        raise HTTPException(detail="Blend image failed",
                            status_code=status.HTTP_400_INTERNAL_SERVER_ERROR)

    return {
        "image": f"{configs.DISTRIBUTION_DOMAIN_NAME}/{s3_key}"
    }
