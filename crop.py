import numpy as np
from config import CropCfg

def apply_crop(img: np.ndarray, cfg: CropCfg) -> tuple[np.ndarray, str, float]:
    if not cfg.enabled or cfg.mode == "none":
        return img, "disabled", 1.0
    return img, "passthrough", 1.0
