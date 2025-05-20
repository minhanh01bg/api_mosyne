from fastapi import HTTPException
from modules.status import schemas
from modules.utils import call_api
from configs import configs


async def status_service(data: schemas.Status):
    configs.logger.info(f"Mosyne: {data.type} status")
    api_url = configs.API_URL_REMOVE_BACKGROUND_STATUS
    api_key = configs.API_KEY_HIEUVM
    if data.type == "remove_background":
        api_url = configs.API_URL_REMOVE_BACKGROUND_STATUS
        api_key = configs.API_KEY_MOSYNE
    elif data.type == "extend_image":
        api_url = configs.API_URL_EXTEND_IMAGE_STATUS
        api_key = configs.API_KEY_MOSYNE
    elif data.type == "replace_background_prompt":
        api_url = configs.API_URL_REPLACE_BACKGROUND_PROMPT_STATUS
        api_key = configs.API_KEY_MOSYNE
    elif data.type == "replace_background_image":
        api_url = configs.API_URL_REPLACE_BACKGROUND_IMAGE_STATUS
        api_key = configs.API_KEY_HIEUVM
    elif data.type == "text_to_image":
        api_url = configs.API_URL_TEXT2IMAGE_REALISTIC_VISION_STATUS
        api_key = configs.API_KEY_MOSYNE
    elif data.type == "remove_anything":
        api_url = configs.API_URL_REMOVE_ANYTHING_STATUS
        api_key = configs.API_KEY_MOSYNE
    else:
        raise HTTPException(detail="Invalid type", status_code=400)
    
    output = await call_api(api_key, api_url + "/"+data.id, payload={})
    if output.get("status") == "FAILED":
        raise HTTPException(detail="Remove background status failed", status_code=400)
    if output.get("status") == "COMPLETED":
        if "output" not in output:
            raise HTTPException(detail="Remove background status failed", status_code=400)
        if "result_base64" in output['output']:
            return {"image": output['output']['result_base64'], "status": output['status']}
        if "image" not in output['output']:
            raise HTTPException(detail="Remove background status failed", status_code=400)
        return {"image": output['output']['image'], "status": output['status']}
    else:
        return output
    
