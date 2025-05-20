from pydantic import BaseModel
from typing import List, Optional

class Point(BaseModel):
    x: float
    y: float

class Mask(BaseModel):
    points: List[Point]

class RemoveAnythingRequest(BaseModel):
    masks: List[Mask]
    image: str
    user_id: str
    sliderValue: float



