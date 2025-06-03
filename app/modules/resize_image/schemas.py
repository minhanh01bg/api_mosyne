from pydantic import BaseModel

class ResizeImageRequest(BaseModel):
    image: str
    width: float
    height: float
    user_id: str
