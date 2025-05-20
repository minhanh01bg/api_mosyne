from modules.utils import call_api
from configs import configs
from modules.remove_anything import schemas
from fastapi import HTTPException

async def remove_anything_service(data: schemas.RemoveAnythingRequest):
    configs.logger.info("Remove anything")
    payload = {
        "masks": data.masks,
        "image_url": data.image,
        "user_id": data.user_id,
        "sliderValue": data.sliderValue
    }
    payload = data.dict()
    payload["image_url"] = payload.pop("image")
    output = await call_api(configs.API_KEY_MOSYNE, configs.API_URL_REMOVE_ANYTHING, payload)
    if output.get("status") == "FAILED":
        raise HTTPException(detail="Remove anything failed", status_code=400)
    return output