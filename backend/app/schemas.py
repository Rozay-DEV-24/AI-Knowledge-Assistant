from pydantic import BaseModel, Field
from typing import Literal, List, Dict

SportName = Literal["tennis", "padel", "pickleball"]

class CalibrationPoint(BaseModel):
    x: float
    y: float

class CalibrationPayload(BaseModel):
    sport: SportName
    corners_px: List[CalibrationPoint] = Field(..., description="Order: top-left, top-right, bottom-right, bottom-left")

class ProcessResponse(BaseModel):
    job_id: str
    duration_s: float
    players: List[str]
    distance_m: Dict[str, float]
    heatmap_png_path: str
    court_image_png_path: str
    meta: Dict[str, str]
