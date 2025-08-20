from typing import Tuple, Literal, List
import numpy as np
import cv2

SportName = Literal["tennis", "padel", "pickleball"]

COURT_DIMS = {
    "tennis": (23.77, 8.23),
    "padel": (20.0, 10.0),
    "pickleball": (13.41, 6.10),
}

def get_court_dims(sport: SportName) -> Tuple[float, float]:
    return COURT_DIMS[sport]

def compute_homography(corners_px: List[Tuple[float, float]], sport: SportName) -> np.ndarray:
    L, W = get_court_dims(sport)
    src = np.array(corners_px, dtype=np.float32)
    dst = np.array([[0,0],[L,0],[L,W],[0,W]], dtype=np.float32)
    H, _ = cv2.findHomography(src, dst, method=0)
    if H is None:
        raise ValueError("Homography computation failed")
    return H

def warp_points(H: np.ndarray, pts_px: np.ndarray) -> np.ndarray:
    pts = cv2.perspectiveTransform(pts_px[None, :, :].astype(np.float32), H)[0]
    return pts
