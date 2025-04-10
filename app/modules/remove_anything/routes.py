from fastapi import APIRouter, Depends, HTTPException, status
from auth.utils import check_permanent_token

remove_anything_router = APIRouter()
@remove_anything_router.post('/remove_anything', status_code=status.HTTP_200_OK)
async def remove_anything(
    check=Depends(check_permanent_token)
):
    pass