import aiohttp
from configs import configs
from fastapi import UploadFile
import time

from PIL import Image
import base64, io
import uuid
import random
import numpy as np
from datetime import datetime
import re

session = None

async def init_session():
    global session
    if session is None:
        session = aiohttp.ClientSession()

async def close_session():
    global session
    if session:
        await session.close()
        session = None

async def call_api(api_key, url, payload):
    global session
    if session is None:
        print("Init session")
        await init_session() 

    headers = {"Authorization": f"Bearer {api_key}",
               "Content-Type": "application/json"}
    
    async with session.post(url, json={"input": payload}, headers=headers) as response:
        api_response = await response.json()

    return api_response

def random_filename(user_id:str, extension='png'):
    timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')

    return f"{user_id}_{timestamp}_{uuid.uuid4().hex}.{extension}"

def cosine_similarity(v1, v2):
    dot_product = np.dot(v1,v2)
    norm_v1 = np.linalg.norm(v1)
    norm_v2 = np.linalg.norm(v2)
    return dot_product / (norm_v1 * norm_v2)

def save_base64_image(base64_image:str, image_url: str):
    Image.open(io.BytesIO(base64.b64decode(base64_image))).save(image_url)

async def convert_to_base64(file: UploadFile):
    # Read the uploaded file as bytes
    image_bytes = await file.read()
    # Convert bytes to base64 string
    base64_str = base64.b64encode(image_bytes).decode("utf-8")

    return base64_str

def pil_to_base64(pil_img, format='PNG'):
    buffered = io.BytesIO()
    pil_img.save(buffered, format=format)
    img_str = base64.b64encode(buffered.getvalue()).decode('utf-8')
    return img_str

def generate_seed():
    return random.randint(0, 10**18 - 1)