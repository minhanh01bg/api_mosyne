
from pydantic import BaseModel


class BlendImage(BaseModel):
    removed_image: str
    restored_image: str
    mask: str
    alpha: float
    user_id: str

class UpscaleImage(BaseModel):
    image: str
    # upscale_by: int
    user_id: str

