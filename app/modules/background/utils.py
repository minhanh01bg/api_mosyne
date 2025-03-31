from PIL import Image, ImageOps, ExifTags
import base64
import numpy as np
import io
import json
def base64_to_numpy(image):
    image_data = base64.b64decode(image)
    pil_image = Image.open(io.BytesIO(image_data))
    try:
        for orientation in ExifTags.TAGS.keys():
            if ExifTags.TAGS[orientation] == 'Orientation':
                break
        exif = pil_image._getexif()
        if exif is not None:
            orientation = exif.get(orientation, None)
            if orientation == 3:
                pil_image = pil_image.rotate(180, expand=True)
            elif orientation == 6:
                pil_image = pil_image.rotate(270, expand=True)
            elif orientation == 8:
                pil_image = pil_image.rotate(90, expand=True)
    except AttributeError:
        pass
    
    return np.array(pil_image.convert("RGB"))

def pil_to_base64(result):
    buffered_image = io.BytesIO()
    if "exif" in result.info:
        exif = result.info.get("exif")
        result = ImageOps.exif_transpose(result)
    result.save(buffered_image, format="WebP", lossless=True)
    image_base64 = base64.b64encode(buffered_image.getvalue()).decode('utf-8')
    return image_base64

def remove_bg(pil_image, masks):
    pil_image = Image.fromarray(base64_to_numpy(pil_image))
    print(np.array(pil_image).shape)
    for mask in masks:
        # Convert mask to binary (0 or 255)
        mask = base64_to_numpy(mask)
        print(mask.shape)
        mask_image = Image.fromarray(mask).convert("L")
        mask_image = mask_image.resize(pil_image.size)
        
        # Ensure the image has an alpha channel
        pil_image.putalpha(mask_image)
    # pil_image.save('./results/test.png')
    pil_image = pil_to_base64(pil_image)
    return pil_image

def get_data_remove_background_payload(image_origin, rem_mode="RMBG-2.0"):
    with open('modules/background/models/remove_background.json', 'r') as file:
        data = json.load(file)
    
    data['1']['inputs']['image'] = image_origin

    data['3']['inputs']['rem_mode'] = rem_mode

    return data