import cv2
import numpy as np
from aws.config import S3Client

s3_client = S3Client()
def blend_removed_into_restored(restored_img, removed_img, mask, alpha: float = 0.5):
    """
    Blend một phần từ removed_img vào restored_img theo mask và alpha
    """
    # Chuẩn hóa mask
    if mask.dtype != np.float32:
        mask = mask.astype(np.float32) / 255.0
    if len(mask.shape) == 2:
        mask = np.expand_dims(mask, axis=2)

    # Resize nếu cần
    if restored_img.shape != removed_img.shape:
        removed_img = cv2.resize(removed_img, (restored_img.shape[1], restored_img.shape[0]))

    # Blend phần vùng mask
    blended_part = restored_img * (1 - alpha) + removed_img * alpha

    # Apply theo mask vào restored_img
    output = restored_img * (1 - mask) + blended_part * mask
    return output.astype(np.uint8)

# removed_img = cv2.imread("/home/minhthuy/Pictures/product/removed_background.png")
# restored_img = cv2.imread("/home/minhthuy/Pictures/product/ComfyUI_00005_.png")
# mask = cv2.imread("/home/minhthuy/Pictures/product/mask.png", 0)

# blended = blend_removed_into_restored(restored_img, removed_img, mask, alpha=0.6)
# cv2.imwrite("blended.jpg", blended)