from bson import ObjectId
from modules.upscale.routes import upscale_router
from modules.fill_anything.routes import fillAnything
from modules.text_to_image.routes import text2imge
from modules.background.routes import background
from modules.remove_anything.routes import remove_anything_router
from modules.status.routes import status_router
from modules.resize_image.routes import resize_image_router

from exceptions import AppBaseException
from modules.utils import init_session, close_session
from datetime import datetime
from auth.utils import create_access_token, pwd_context
from fastapi.middleware.cors import CORSMiddleware
from configs import configs
from auth import models
from database import users_collection, tokens_collection
from auth.routes import auth
from fastapi import FastAPI, Request, status
from fastapi.responses import JSONResponse
from fastapi.staticfiles import StaticFiles
import warnings
warnings.filterwarnings('ignore')


app = FastAPI()


origins = ["*", ]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.mount(f"/alembic", StaticFiles(directory="alembic"), name="alembic")

app.include_router(resize_image_router, prefix=configs.ROUTER, tags=['Resize image'])
app.include_router(remove_anything_router,
                   prefix=configs.ROUTER, tags=['Remove anything'])
app.include_router(upscale_router, prefix=configs.ROUTER, tags=['Upscale'])
app.include_router(text2imge, prefix=configs.ROUTER, tags=['Text to image'])
app.include_router(background, prefix=configs.ROUTER, tags=['Background'])
app.include_router(fillAnything, prefix=configs.ROUTER, tags=['Fill anything'])
app.include_router(auth, prefix=configs.ROUTER, tags=['Auth'])
app.include_router(status_router, prefix=configs.ROUTER, tags=['Status'])

async def create_superuser(
    username: str,
    password: str,
    is_superadmin: bool = True,
    is_admin: bool = True,
    is_user: bool = True,
):
    """
    Tạo một superuser nếu chưa tồn tại.
    """

    # Kiểm tra nếu user đã tồn tại
    existing_user = await users_collection.find_one({"username": username})

    if existing_user:
        print(f"✅ Superuser '{username}' already exists in MongoDB!")
        return

    # Hash password
    hashed_password = pwd_context.hash(password)

    # Tạo user theo model UserDB
    superuser_data = models.UserDB(
        id=str(ObjectId()),
        username=username,
        hashed_password=hashed_password,
        is_superadmin=is_superadmin,
        is_admin=is_admin,
        is_user=is_user,
        created_time=datetime.utcnow(),
        updated_time=datetime.utcnow(),
    ).model_dump(by_alias=True, exclude={"id"})

    await users_collection.insert_one(superuser_data)
    print(f"✅ Superuser '{username}' created in MongoDB!")

    # Tạo access token mới
    access_token, to_encode = await create_access_token(data={"sub": username})
    expired_at = datetime.fromtimestamp(to_encode.get("exp"))

    # Lưu token vào database theo model TokenDB
    token_data = models.TokenDB(
        username=username,
        access_token=access_token,
        expired_at=expired_at
    ).model_dump(by_alias=True)

    await tokens_collection.insert_one(token_data)


@app.on_event("startup")
async def startup_event():
    await create_superuser(
        username=configs.toml_settings['superuser']['username'],
        password=configs.toml_settings['superuser']['password'],
    )

    # init session
    await init_session()


@app.on_event("shutdown")
async def shutdown_event():
    await close_session()


@app.exception_handler(AppBaseException)
async def app_base_exception_handler(request: Request, exc: AppBaseException):
    return JSONResponse(
        status_code=exc.status_code,
        content={"error_code": exc.error_code, "detail": exc.detail}
    )


@app.get('/', status_code=status.HTTP_200_OK)
async def home():
    return {"message": "Server is running!"}
