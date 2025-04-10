from pydantic import BaseModel
from typing import List

class Point(BaseModel):
    x: float
    y: float

class Mask(BaseModel):
    points: List[Point]

class FillAnythingSchemas(BaseModel):
    mask: List[Mask]
    sliderValue: float
    prompt: str
    image: str
    user_id: str
