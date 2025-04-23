from fastapi import HTTPException
from modules.background import schemas
from modules.utils import call_api
from configs import configs

from modules.background.utils import remove_bg


async def remove_background_service(data: schemas.RemoveBackground):
    configs.logger.info("Mosyne: remove background")

    payload = {"image_url": data.image, "user_id": data.user_id}
    output = await call_api(configs.API_KEY_MOSYNE, configs.API_URL_REMOVE_BACKGROUND, payload=payload)
    if "output" not in output:
        raise HTTPException(detail="Remove background failed", status_code=400)
    return output['output']['image']


async def replace_background_prompt_service(data: schemas.ReplaceBackgroundPrompt):
    configs.logger.info("Mosyne: replace background from prompt")
    payload = {
        "image_url": data.image,
        "prompt": data.prompt,
        "user_id": data.user_id,
    }
    output = await call_api(api_key=configs.API_KEY_HIEUVM, url=configs.API_URL_REPLACE_BACKGROUND_PROMPT, payload=payload)
    if "output" not in output:
        raise HTTPException(
            detail="Replace background from prompt failed", status_code=400)
    return output['output']['image']


async def replace_background_image_service(data: schemas.ReplaceBackgroundImage):
    configs.logger.info("Mosyne: replace background from image")
    payload = {
        "image_url": data.image,
        "background_url": data.background,
        "user_id": data.user_id,
    }

    output = await call_api(api_key=configs.API_KEY_HIEUVM, url=configs.API_URL_REPLACE_BACKGROUND_IMAGE, payload=payload)

    if "output" not in output:
        raise HTTPException(
            detail="Replace background from image failed", status_code=400)
    return output['output']['image']


async def extend_image(data: schemas.ExtendImage):
    payload = {
        "image_url": data.image,
        "left": data.left,
        "right": data.right,
        "top": data.top,
        "bottom": data.bottom,
        "user_id": data.user_id,
    }

    output = await call_api(api_key=configs.API_KEY_MOSYNE, url=configs.API_URL_EXTEND_IMAGE, payload=payload)
    if "output" not in output:
        raise HTTPException(detail="Extend image failed", status_code=400)
    return output['output']['image']


async def remove_background_v2_service(data: schemas.RemoveBackgroundV2):
    source = data.source
    mask = data.mask
    result_base64 = remove_bg(source, mask)

    img_base64s = []
    img_base64s.append(result_base64)
    return {
        "image": img_base64s
    }
