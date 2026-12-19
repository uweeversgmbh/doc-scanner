from fastapi import FastAPI, File, Form, Query, Response, UploadFile
from config import config_hash, parse_config
from crop import apply_crop
from illum import apply_illum
from ingest import load_image
from ocr import render_ocr_pdf
from pdf_out import encode_jpeg

app = FastAPI(title="doc-scanner", version="2.0.0")

@app.get("/health")
def health():
    return {"status": "ok"}

@app.post("/process")
async def process_page(
    file: UploadFile = File(...),
    config: str | None = Form(default=None),
    output_format: str = Query(default="pdf", pattern="^(pdf|jpeg)$"),
):
    raw = await file.read()
    cfg, cfg_valid = parse_config(config)
    img = load_image(raw, cfg.ingest)
    if img is None:
        return Response(status_code=400, content=b"invalid image")
    img, crop_mode, crop_ratio = apply_crop(img, cfg.crop)
    img, illum_mode = apply_illum(img, cfg.illum)
    headers = {
        "X-Config-Valid": "true" if cfg_valid else "fallback",
        "X-Scanner-Config-Hash": config_hash(cfg),
        "X-Crop-Mode": crop_mode,
        "X-Crop-Ratio": str(crop_ratio),
        "X-Illum-Mode": illum_mode,
        "X-OCR-Enabled": str(cfg.ocr.enabled).lower(),
        "X-OCR-Lang": cfg.ocr.lang,
    }
    if output_format == "jpeg":
        encoded = encode_jpeg(img, cfg.pdf)
        if encoded is None:
            return Response(status_code=500, content=b"encode failed")
        return Response(content=encoded, media_type="image/jpeg", headers=headers)
    pdf_bytes = render_ocr_pdf(img, cfg.ocr, cfg.pdf)
    return Response(content=pdf_bytes, media_type="application/pdf", headers=headers)
