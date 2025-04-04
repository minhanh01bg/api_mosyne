from sqlalchemy.orm import Session
from auth import models
from datetime import datetime, timezone
from auth import schemas
from auth.utils import (
    create_access_token, check_auth_admin, pwd_context, oauth2_scheme, security, get_current_user
)
from fastapi import HTTPException, status
from database import tokens_collection, users_collection


async def update_token(username: str, access_token: str, expired_at: datetime):
    token_data = models.TokenDB(
        username=username,
        access_token=access_token,
        expired_at=expired_at
    ).model_dump(by_alias=True)

    await tokens_collection.update_one(
        {"username": username},
        {"$set": token_data},
        upsert=True  # create if not token in mongodb
    )

async def get_token_by_user_id(username: str):
    return await tokens_collection.find_one({"username": username})


async def authenticate_user(username: str, password: str):
    user = await users_collection.find_one({"username": username})
    
    if not user:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=[{"msg": "User not found"}]
        )

    if not pwd_context.verify(password, user["hashed_password"]):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail=[{"msg": "Incorrect password"}]
        )
    
    return user


async def login_for_access_token(username: str, password: str):
    user = await authenticate_user(username, password)
    if not user:
        return None

    # check token expired
    token = await get_token_by_user_id(username)
    # print(token['expired_at'])  
    expired_at = token["expired_at"]
    if isinstance(expired_at, str):  # Nếu expired_at là chuỗi, chuyển về datetime
        expired_at = datetime.fromisoformat(expired_at)

    # Chuyển về UTC nếu chưa có timezone
    if expired_at.tzinfo is None:
        expired_at = expired_at.replace(tzinfo=timezone.utc)

    if token and expired_at >= datetime.now(timezone.utc):
        access_token = token["access_token"]
    else:
        access_token, to_encode = await create_access_token(data={"sub": username})
        expiration_date = datetime.fromtimestamp(to_encode.get("exp"))

        await update_token(username, access_token, expiration_date)

    return {"access_token": access_token, "token_type": "bearer"}