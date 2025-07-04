from fastapi import HTTPException
from modules.status import schemas
from modules.utils import call_api
from configs import configs
from aws.config import S3Client
from modules.utils import random_filename
from PIL import Image
import io,base64

s3_client = S3Client()

async def status_service(data: schemas.Status):
    configs.logger.info(f"Mosyne: {data.type} status")
    api_url = configs.API_URL_REMOVE_BACKGROUND_STATUS
    api_key = configs.API_KEY_HIEUVM
    if data.type == "remove_background":
        api_url = configs.API_URL_REMOVE_BACKGROUND_STATUS
        api_key = configs.API_KEY_MOSYNE
    elif data.type == "resize_image":
        api_url = configs.API_URL_EXTEND_IMAGE_STATUS
        api_key = configs.API_KEY_MOSYNE
    elif data.type == "replace_background_prompt":
        api_url = configs.API_URL_REPLACE_BACKGROUND_PROMPT_STATUS
        api_key = configs.API_KEY_MOSYNE
    elif data.type == "replace_background_image":
        api_url = configs.API_URL_REPLACE_BACKGROUND_IMAGE_STATUS
        api_key = configs.API_KEY_EDUPROMPT
    elif data.type == "text_to_image":
        api_url = configs.API_URL_TEXT2IMAGE_REALISTIC_VISION_STATUS
        api_key = configs.API_KEY_MOSYNE
    elif data.type == "remove_anything":
        api_url = configs.API_URL_REMOVE_ANYTHING_STATUS
        api_key = configs.API_KEY_MOSYNE
    elif data.type == "upscale":
        api_url = configs.API_URL_UPSCALE_IMAGE_STATUS
        api_key = configs.API_KEY_MOSYNE
    elif data.type=="generate_image":
        api_url = configs.API_URL_TEXT2IMAGE_DYNA_STATUS
        api_key = configs.API_KEY_EDUPROMPT
    else:
        raise HTTPException(detail="Invalid type", status_code=400)
    
    output = await call_api(api_key, api_url + "/"+data.id, payload={})
    
        
    if output.get("status") == "FAILED":
        configs.logger.info(f"Failed: {output} - {data.type}")
        raise HTTPException(detail="Remove background status failed", status_code=400)
    
    if data.type == "generate_image":
        images = output.get("output", {}).get("images", [])
        if images == []:
            return output
        
        results = []
        for img in images:
            file_name = random_filename(user_id="test", extension="png")
            img_pil = Image.open(io.BytesIO(base64.b64decode(img)))
            s3_key_folder = (
                f"{data.user_id}/generate_image"
            )
            check, s3_key = s3_client.upload_image(img_pil, file_name, s3_key_folder)
            
            if check:
                results.append(f"{configs.DISTRIBUTION_DOMAIN_NAME}/{s3_key}")

        if not results:
            raise HTTPException(
                status_code=400, detail="Error: No image URLs in response")

        return {"images": results, "status": "COMPLETED"}

    if output.get("status") == "COMPLETED":
        print(output)
        configs.logger.info(f"Completed: {output} - {data.type}")
        if "output" not in output:
            raise HTTPException(detail="Remove background status failed", status_code=400)
        if "image" not in output['output']:
            raise HTTPException(detail="Remove background status failed", status_code=400)
        return {"image": output['output']['image'], "status": output['status']}
    else:
        return output
    
