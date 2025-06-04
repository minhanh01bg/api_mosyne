from pydantic import BaseModel, Field
from typing import Optional
class Status(BaseModel):
    id: str
    type: str
    user_id: Optional[str] = Field(default=None)