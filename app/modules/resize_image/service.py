from PIL import Image, ImageOps, ImageDraw
from modules.resize_image import schemas
import requests
import io
from aws.config import S3Client
from configs import configs
from fastapi import HTTPException, status
from modules.utils import call_api

s3_client = S3Client()

def zoom_image(width, height, image, user_id):
    origin_width, origin_height = image.size

    # zoom in 
    scale = max(width / origin_width, height / origin_height)
    new_width = int(scale * origin_width)
    new_height = int(scale * origin_height)
    resized_img = image.resize((new_width, new_height), Image.LANCZOS)

    # find location to crop
    left = (new_width - width) // 2
    top = (new_height - height) // 2
    right = left + width
    bottom = top + height
    cropped_img = resized_img.crop((left, top,right, bottom)) # lấy phần crop chứ ko phải crop nó đi

    # check, s3_key_2 = s3_client.upload_image(cropped_img, f"resize_by_{user_id}_{width}_{height}_zoom_fill.png", s3_key_folder)
    # if not check:
    #     raise HTTPException(detail="Blend image failed",
    #                         status_code=status.HTTP_400_INTERNAL_SERVER_ERROR)
    return cropped_img

def test_padding_visual(image_path: str, padding: dict, save_path: str):
    """
    Resize ảnh về height=1024 và vẽ lại padding (đã được scale từ origin).
    
    Args:
        image_path: Đường dẫn ảnh gốc.
        padding: dict chứa pad_left, pad_right, pad_top, pad_bottom (theo pixel sau scale).
        save_path: Đường dẫn lưu ảnh output.
    """
    image = Image.open(image_path).convert("RGBA")
    origin_width, origin_height = image.size

    # Scale về chiều cao 1024 (giữ tỉ lệ)
    target_height = 1024
    scale = target_height / origin_height
    new_width = int(origin_width * scale)
    resized_img = image.resize((new_width, target_height), Image.LANCZOS)

    # Tạo ảnh để vẽ lên
    draw = ImageDraw.Draw(resized_img)

    pad_left = int(padding["left"])
    pad_right = int(padding["right"])
    pad_top = int(padding["top"])
    pad_bottom = int(padding["bottom"])

    # Vẽ vùng padding (dùng outline để dễ thấy)
    # Left
    draw.rectangle([0, 0, pad_left, target_height], outline="red")
    # Right
    draw.rectangle([new_width - pad_right, 0, new_width, target_height], outline="blue")
    # Top
    draw.rectangle([0, 0, new_width, pad_top], outline="green")
    # Bottom
    draw.rectangle([0, target_height - pad_bottom, new_width, target_height], outline="orange")

    resized_img.save(save_path)

async def resize_image_service(data: schemas.ResizeImageRequest):
    configs.logger.info(f'Resize image: data request: {data}')
    
    response = requests.get(data.image)
    image = Image.open(io.BytesIO(response.content))
    image = ImageOps.exif_transpose(image)
    
    origin_width, origin_height = image.size
    # 
    width = data.width
    height = data.height

    scale = min(width / origin_width, height/origin_height)
    new_width = int(scale * origin_width)
    new_height = int(scale * origin_height)

    resized_img = image.resize((new_width, new_height), Image.LANCZOS)

    # fill
    new_img = Image.new("RGBA", (width, height), (0, 0, 0, 0))

    # tọa độ góc trái
    paste_x = (width - new_width) // 2
    paste_y = (height - new_height) // 2

    resized_img = resized_img.convert("RGBA")
    # Dán ảnh vào canvas
    new_img.paste(resized_img, (paste_x, paste_y), resized_img)
    link_1 = f'alembic/resize_by_{data.user_id}_{width}_{height}_fill.png'
    link_2 = f'alembic/resize_by_{data.user_id}_{width}_{height}_zoom_fill.png'
    new_img.save(link_1)
    # zoom fill
    cropped_image = zoom_image(width, height, image, data.user_id)
    cropped_image.save(link_2)

    pad_left_px = (width - new_width) // 2
    pad_top_px = (height - new_height) // 2
    # lý do tính như dưới là để tránh trường hợp lẻ số khi // 2, thực thế có thể lấy top == bottom, left == right
    # pad_right_px = width - new_width - pad_left_px 
    # pad_bottom_px = height - new_height - pad_top_px

    pad_left_origin = pad_left_px / scale
    pad_top_origin = pad_top_px / scale
    # pad_right_origin = pad_right_px / scale
    # pad_bottom_origin = pad_bottom_px / scale

    scale_final = 1024 / origin_height
    payload = {
        "image_url": data.image,
        "left": int(pad_left_origin * scale_final),
        "top": int(pad_top_origin * scale_final),
        "right": int(pad_left_origin * scale_final),
        "bottom": int(pad_top_origin * scale_final),
        "user_id": data.user_id
    }
    # test_padding_visual(link_1, payload, f"alembic/padding_visual_{data.user_id}.png")
    output = await call_api(api_key=configs.API_KEY_MOSYNE, url=configs.API_URL_EXTEND_IMAGE, payload=payload)

    configs.logger.info(f'Resize image: payload runpod: {payload}')
    configs.logger.info(f'Resize image: output runpod: {output}')
    
    return {
        "image_reset": f"{configs.DOMAIN_LOCAL}/{link_1}",
        "image_zoom": f"{configs.DOMAIN_LOCAL}/{link_2}",
        "payload": payload,
        "id": output.get("id"),
        "status": output.get("status")
    }
