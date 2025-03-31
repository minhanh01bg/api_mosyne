from modules.text_to_image import schemas
from modules.utils import call_api
from configs import configs

async def text_to_image_service(data: schemas.TextToImage):
    configs.logger.info('Mosyne: text to image')
    
    payload = {"prompt": data.prompt, "user_id":data.user_id}
    output = await call_api(api_key=configs.API_KEY_EDUPROMPT, url=configs.API_URL_TEXT2IMAGE_REALISTIC_VISION,payload=payload)
    if "output" not in output:
        return output
    return output['output']['image']
