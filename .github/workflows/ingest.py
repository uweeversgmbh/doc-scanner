import io
import cv2
import numpy as np
from PIL import Image, ImageOps
from config import IngestCfg

def load_image(raw: bytes, cfg: IngestCfg) -> np.ndarray | None:
    try:
        pil = Image.open(io.BytesIO(raw))
        if cfg.exif_rotate:
            pil = ImageOps.exif_transpose(pil)
        rgb = np.array(pil.convert("RGB"))
        img = cv2.cvtColor(rgb, cv2.COLOR_RGB2BGR)
    except Exception:
        arr = np.frombuffer(raw, dtype=np.uint8)
        img = cv2.imdecode(arr, cv2.IMREAD_COLOR)
        if img is None:
            return None

    h, w = img.shape[:2]
    longest = max(h, w)
    if longest > cfg.max_side_px:
        scale = cfg.max_side_px / float(longest)
        img = cv2.resize(img, (int(round(w * scale)), int(round(h * scale))), interpolation=cv2.INTER_AREA)

    if not cfg.preserve_color:
        gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
        img = cv2.cvtColor(gray, cv2.COLOR_GRAY2BGR)
    return img
