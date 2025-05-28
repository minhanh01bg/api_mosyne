from modules.upscale import schemas
from modules.utils import call_api
from configs import configs
from fastapi import HTTPException


async def upscale_image_service(data: schemas.UpscaleImage):
    print(data)
    payload = {
        "image_url": data.image,
        # "upscale_by": data.upscale_by,
        "user_id": data.user_id,
    }

    output = await call_api(api_key=configs.API_KEY_VMH, url=configs.API_URL_UPSCALE_IMAGE, payload=payload)
    if output.get("status") == "FAILED":
        raise HTTPException(detail="Remove anything failed", status_code=400)
    return output
    # if "output" not in output:
    #     raise HTTPException(detail="Upscale image failed", status_code=400)

    # return output["output"]["image"]
