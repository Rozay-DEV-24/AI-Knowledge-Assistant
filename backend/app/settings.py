from pydantic import BaseModel
from functools import lru_cache

class Settings(BaseModel):
    YOLO_MODEL: str = "yolo11n.pt"
    MAX_VIDEO_SECONDS: int = 120
    TMP_DIR: str = "./_jobs"

@lru_cache
def get_settings() -> Settings:
    return Settings()
