from pathlib import Path

DATA_DIR = Path("data")
DATA_DIR.mkdir(exist_ok=True)

JOBS_DIR = DATA_DIR / "jobs"
JOBS_DIR.mkdir(exist_ok=True)

# Court polygon in image pixel coordinates OR normalized [0,1].
# Replace with your calibration; default accepts whole frame.
COURT_POLY = [(0,0),(1,0),(1,1),(0,1)]
POLY_NORMALIZED = True

# YOLO params
YOLO_WEIGHTS = "yolov8s.pt"
YOLO_CONF = 0.35
YOLO_IOU = 0.5
YOLO_IMGSZ = 960
YOLO_CLASSES = [0, 32]  # person, sports ball

# Smoothing
EMA_ALPHA = 0.4
KALMAN_ENABLED = False
