from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import Union, Annotated
from fastapi.security import OAuth2PasswordBearer, OAuth2PasswordRequestForm
from database import get_db
from auth.utils import (
    create_access_token, check_auth_admin, pwd_context, oauth2_scheme, security, get_current_user, create_permanent_jwt, check_permanent_token
)
from auth.service import login_for_access_token
import auth.schemas as schemas
from auth import models
from datetime import datetime
from auth.service import update_token
from database import users_collection, permanent_tokens_collection

auth = APIRouter()


@auth.post("/login", response_model=schemas.Token, status_code=status.HTTP_200_OK)
async def access_token(form_data: OAuth2PasswordRequestForm = Depends()):
    output = await login_for_access_token(form_data.username, form_data.password)

    if not output:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail=[{"msg": "Incorrect username or password"}],
            headers={"WWW-Authenticate": "Bearer"},
        )

    return output


@auth.post('/change_password')
async def change_password(
    data: schemas.ChangePasswordRequest,
    # user=Depends(get_current_user),
    user: models.UserDB = Depends(get_current_user),
):

    if user["username"] != data.username:
        raise HTTPException(
            status_code=403, detail="You can only change your own password")

    # check old password
    if not pwd_context.verify(data.old_password, user["hashed_password"]):
        raise HTTPException(status_code=400, detail="Incorrect old password")

    # Hash password
    hashed_new_password = pwd_context.hash(data.new_password)
    await users_collection.update_one(
        {"username": user["username"]},
        {"$set": {
            "hashed_password": hashed_new_password,
            "updated_time": datetime.utcnow()
        }}
    )

    # create new token
    new_token, to_encode = await create_access_token(data={"sub": user["username"]})
    expired_at = datetime.fromtimestamp(to_encode.get("exp"))

    await update_token(user["username"], new_token, expired_at)

    return {"message": "Password updated successfully"}


@auth.post('/create_access_token', status_code=status.HTTP_201_CREATED, response_model=schemas.CreateAccessToken)
async def create_at(user=Depends(check_auth_admin)):
    admin_username = user.get("username")
    time = datetime.utcnow()
    new_token = create_permanent_jwt({"sub": admin_username,"created_time": f"{time}"})
    # Lưu token vào MongoDB
    token_doc = models.PermanentTokenDB(
        access_token=new_token,
        username=admin_username,
        created_time=time,
    )
    await permanent_tokens_collection.insert_one(token_doc.model_dump())
    return {"access_token": new_token, "username": admin_username}

@auth.post('/test_token', status_code=status.HTTP_200_OK)
async def test_token(user=Depends(check_permanent_token)):
    return {"message": "Token is valid"}