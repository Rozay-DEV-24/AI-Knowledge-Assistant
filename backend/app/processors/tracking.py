from typing import Dict, List, Tuple
import numpy as np
import cv2
from ultralytics import YOLO
import supervision as sv

PERSON_CLASS_ID = 0

class Tracker:
    def __init__(self, model_path: str):
        self.model = YOLO(model_path)
        self.byte_tracker = sv.ByteTrack()

    def track_players(self, video_path: str, conf: float = 0.35) -> Dict[int, List[Tuple[float, float]]]:
        cap = cv2.VideoCapture(video_path)
        if not cap.isOpened():
            raise FileNotFoundError(video_path)

        trajectories: Dict[int, List[Tuple[float, float]]] = {}
        while True:
            ret, frame = cap.read()
            if not ret:
                break
            results = self.model.predict(frame, conf=conf, classes=[PERSON_CLASS_ID], verbose=False)[0]
            dets = sv.Detections.from_ultralytics(results)
            tracks = self.byte_tracker.update_with_detections(dets)
            for xyxy, track_id in zip(tracks.xyxy, tracks.tracker_id):
                x1,y1,x2,y2 = xyxy
                cx, cy = float((x1+x2)/2), float((y1+y2)/2)
                trajectories.setdefault(int(track_id), []).append((cx, cy))
        cap.release()
        return trajectories
