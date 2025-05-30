from pydantic import BaseModel

class ResizeImageRequest(BaseModel):
    image: str
    width: int
    height: int
    user_id: str
