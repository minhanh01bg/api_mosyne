from modules.text_to_image import schemas
from modules.utils import call_api
from modules.text_to_image.utils import enhance_message
from configs import configs
from fastapi import HTTPException
from PIL import Image
import time, base64, io
from modules.text_to_image.utils import get_prompt_payload
from modules.utils import random_filename
from aws.config import S3Client

s3_client = S3Client()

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

async def generate_image_service(data: schemas.Generate_image) -> dict:
    _start = time.time()
    if data.prompt == "":
        raise HTTPException(detail="Please enter your prompt", status_code=400)
    
    enhanced_prompt = enhance_message(data.prompt)
    payload_data = get_prompt_payload(prompt=enhanced_prompt, number_image=data.number_image)
    payload = {
        "prompt": payload_data,
    }

    response = await call_api(configs.API_KEY_EDUPROMPT, configs.API_URL_TEXT2IMAGE_DYNA, payload)

    if response.get("status") != "COMPLETED":
        raise HTTPException(
            status_code=400, detail="Error in generating image")

    images = response.get("output", {}).get("images", [])
    results = []
    for img in images:
        file_name = random_filename(user_id="test", extension="png")
        img_pil = Image.open(io.BytesIO(base64.b64decode(img)))
        s3_key_folder = (
            f"workshop"
        )
        check, s3_key = s3_client.upload_image(
            img_pil, file_name, s3_key_folder)
        if check:
            results.append(f"{configs.DISTRIBUTION_DOMAIN_NAME}/{s3_key}")

    if not results:
        raise HTTPException(
            status_code=400, detail="Error: No image URLs in response")

    _end = time.time() - _start
    configs.logger.info(f"Generate image - execution time: {_end:.2f}")
    return {"image_urls": results,"prompt":enhanced_prompt, "excution_time": f"{_end:.2f}s"}