from pydantic import BaseModel
from typing import List


class TextToImage(BaseModel):
    prompt: str
    user_id: str


class TextToImageResponse(BaseModel):
    image: str


