import cv2
import numpy as np
from config import IllumCfg

def apply_illum(img: np.ndarray, cfg: IllumCfg) -> tuple[np.ndarray, str]:
    if not cfg.enabled or cfg.method == "none":
        return img, "off"
    if cfg.method == "lab_soft":
        lab = cv2.cvtColor(img, cv2.COLOR_BGR2LAB).astype("float32")
        l_chan = lab[:, :, 0]
        bg = cv2.GaussianBlur(l_chan, (0, 0), sigmaX=cfg.sigma, sigmaY=cfg.sigma)
        bg = np.maximum(bg, 1.0)
        lab[:, :, 0] = np.clip((l_chan / bg) * cfg.target, 0, 255)
        return cv2.cvtColor(lab.astype("uint8"), cv2.COLOR_LAB2BGR), "lab_soft"
    return img, "off"
