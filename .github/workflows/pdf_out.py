import cv2
import numpy as np
from config import PdfCfg

def encode_jpeg(img: np.ndarray, pdf_cfg: PdfCfg) -> bytes | None:
    ok, encoded = cv2.imencode(".jpg", img, [int(cv2.IMWRITE_JPEG_QUALITY), pdf_cfg.jpeg_quality])
    return encoded.tobytes() if ok else None
