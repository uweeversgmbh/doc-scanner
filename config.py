import hashlib
import json
from pydantic import BaseModel, Field

class IngestCfg(BaseModel):
    exif_rotate: bool = True
    max_side_px: int = Field(default=2400, ge=800, le=6000)
    preserve_color: bool = True

class CropCfg(BaseModel):
    enabled: bool = False
    mode: str = "none"
    pad_ratio: float = Field(default=0.05, ge=0.0, le=0.25)
    area_min: float = Field(default=0.25, ge=0.05, le=0.9)
    area_max: float = Field(default=0.88, ge=0.2, le=1.0)
    fallback: str = "none"

class IllumCfg(BaseModel):
    enabled: bool = False
    method: str = "lab_soft"
    sigma: float = Field(default=35.0, ge=5.0, le=200.0)
    target: float = Field(default=240.0, ge=100.0, le=255.0)

class OcrCfg(BaseModel):
    enabled: bool = True
    lang: str = "deu"
    deskew: bool = False
    rotate_pages: bool = False
    skip_text: bool = True

class PdfCfg(BaseModel):
    jpeg_quality: int = Field(default=95, ge=60, le=100)
    resolution: float = Field(default=200.0, ge=72.0, le=600.0)

class PipelineConfig(BaseModel):
    ingest: IngestCfg = IngestCfg()
    crop: CropCfg = CropCfg()
    illum: IllumCfg = IllumCfg()
    ocr: OcrCfg = OcrCfg()
    pdf: PdfCfg = PdfCfg()

def parse_config(raw: str | None) -> tuple[PipelineConfig, bool]:
    if not raw:
        return PipelineConfig(), True
    try:
        return PipelineConfig.model_validate(json.loads(raw)), True
    except Exception:
        return PipelineConfig(), False

def config_hash(cfg: PipelineConfig) -> str:
    return hashlib.sha256(cfg.model_dump_json().encode()).hexdigest()[:12]
