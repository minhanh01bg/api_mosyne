from modules.text_to_image import schemas
from modules.utils import call_api
from configs import configs
from fastapi import HTTPException
async def text_to_image_service(data: schemas.TextToImage):
    configs.logger.info('Mosyne: text to image')
    
    payload = {"prompt": data.prompt, "user_id":data.user_id}
    output = await call_api(api_key=configs.API_KEY_EDUPROMPT, url=configs.API_URL_TEXT2IMAGE_REALISTIC_VISION,payload=payload)
    if "output" not in output:
        raise HTTPException(detail="Text to image failed", status_code=500)
    return output['output']['image']
