from modules.fill_anything import schemas
from configs import configs
from modules.utils import call_api
from fastapi import HTTPException

async def fill_anything_service(data: schemas.FillAnythingSchemas):
    payload = {
        "mask": data.mask,
        "sliderValue": data.sliderValue,
        "prompt": data.prompt,
        "image_url": data.image,
        "user_id": data.user_id,
    }
    
    output = await call_api(api_key=configs.API_KEY_EDUPROMPT, url=configs.API_URL_FILL_ANYTHING,payload=payload)

    if "output" not in output:
        raise HTTPException(detail="Fill anything failed", status_code=400)
    
    return output['output']['image']
