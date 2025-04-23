from modules.text_to_image import schemas
from modules.utils import call_api
from modules.text_to_image.utils import enhance_message
from configs import configs
from fastapi import HTTPException


async def text_to_image_service(data: schemas.TextToImage):
    configs.logger.info('Mosyne: text to image')

    # Enhance the prompt before processing
    enhanced_prompt = enhance_message(data.prompt)
    print(enhanced_prompt)
    # Call the API with the enhanced prompt
    payload = {"prompt": enhanced_prompt, "user_id": data.user_id}
    output = await call_api(api_key=configs.API_KEY_EDUPROMPT, url=configs.API_URL_TEXT2IMAGE_DYNA, payload=payload)
    if "output" not in output:
        raise HTTPException(detail="Text to image failed", status_code=400)
    return output['output']['image']
