from pydantic import BaseModel
from typing import List


class RemoveBackground(BaseModel):
    image: str
    user_id: str


class RemoveBackgroundResponse(BaseModel):
    image: str


class ReplaceBackgroundPrompt(BaseModel):
    image: str
    prompt: str
    user_id: str

class ReplaceBackgroundImage(BaseModel):
    image: str
    background: str
    user_id: str

class ExtendImage(BaseModel):
    image: str
    left: str
    right: str
    top: str
    bottom: str
    user_id: str

class RemoveBackgroundV2(BaseModel):
    source: str
    mask: List[str]

