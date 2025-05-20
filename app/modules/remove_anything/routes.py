from fastapi import APIRouter, Depends, HTTPException, status
from auth.utils import check_permanent_token
from modules.remove_anything import schemas
from modules.remove_anything.service import remove_anything_service
remove_anything_router = APIRouter()

@remove_anything_router.post('/remove_anything', status_code=status.HTTP_200_OK)
async def remove_anything(
    data: schemas.RemoveAnythingRequest,
    check=Depends(check_permanent_token)
):
    """
    Remove anything from image
    """
    # try:
    output = await remove_anything_service(data)
    return output
    # except HTTPException as e:
    #     raise HTTPException(status_code=e.status_code, detail=e.detail)
    # except Exception as e:
    #     raise HTTPException(status_code=status.HTTP_500_INTERNAL_SERVER_ERROR, detail="Internal server error")
    