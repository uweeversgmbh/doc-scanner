import subprocess
import tempfile
from pathlib import Path
import cv2
import numpy as np
from PIL import Image
from config import OcrCfg, PdfCfg

def render_ocr_pdf(img: np.ndarray, ocr_cfg: OcrCfg, pdf_cfg: PdfCfg) -> bytes:
    with tempfile.TemporaryDirectory() as tmp:
        tmp_path = Path(tmp)
        raw_pdf = tmp_path / "raw.pdf"
        out_pdf = tmp_path / "ocr.pdf"
        rgb = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
        Image.fromarray(rgb).save(raw_pdf, format="PDF", resolution=pdf_cfg.resolution)
        if not ocr_cfg.enabled:
            return raw_pdf.read_bytes()
        cmd = ["ocrmypdf", "--language", ocr_cfg.lang, "--output-type", "pdf"]
        if ocr_cfg.deskew:
            cmd.append("--deskew")
        if ocr_cfg.rotate_pages:
            cmd.append("--rotate-pages")
        if ocr_cfg.skip_text:
            cmd.append("--skip-text")
        cmd.extend([str(raw_pdf), str(out_pdf)])
        proc = subprocess.run(cmd, capture_output=True, text=True, timeout=180)
        if proc.returncode != 0 or not out_pdf.exists():
            return raw_pdf.read_bytes()
        return out_pdf.read_bytes()
