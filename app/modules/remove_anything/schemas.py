from pydantic import BaseModel
from typing import List, Optional

class Point(BaseModel):
    x: int
    y: int

class Points(BaseModel):
    points: List[Point]


class RemoveAnythingRequest(BaseModel):
    masks: List[Points]
    image: str
    user_id: str
    sliderValue: Optional[int] = 0