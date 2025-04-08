from pydantic import BaseModel, Field
from datetime import datetime
from bson import ObjectId
from typing import Optional

class UserBase(BaseModel):
    username: str = Field(..., min_length=3, max_length=50)


class UserCreate(UserBase):
    password: str


class UserDB(UserBase):
    id: str  # Chuyển từ ObjectId về string
    hashed_password: str
    is_superadmin: bool = False
    is_admin: bool = False
    is_user: bool = True
    created_time: datetime
    updated_time: datetime

    class Config:
        from_attributes = True  # Hỗ trợ chuyển từ dict/database model

class TokenBase(BaseModel):
    username: str
    access_token: str
    expired_at: datetime


class TokenDB(TokenBase):
    class Config:
        from_attributes = True

class PermanentTokenBase(BaseModel):
    username: str
    access_token: str
    
    

class PermanentTokenDB(PermanentTokenBase):
    created_time: datetime = Field(default_factory=datetime.utcnow)
    
    class Config:
        from_attributes = True