# backend/app/main.py
import logging
from fastapi import FastAPI, UploadFile, File, Form, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import FileResponse, JSONResponse
import os, time, json
import numpy as np

from .schemas import ProcessResponse, SportName
from .settings import get_settings
from .processors.tracking import Tracker
from .processors.court import compute_homography, get_court_dims, warp_points
from .processors.metrics import compute_distance_meters, assign_two_players
from .processors.heatmap import make_heatmap_png
from .utils.io import temp_job_dir, save_upload

logger = logging.getLogger("videometrics")
logging.basicConfig(level=logging.INFO)

app = FastAPI(title="Videometrics MVP")

# ✅ Be explicit; wildcard + credentials can be flaky in some browsers
origins = ["http://localhost:5173", "http://127.0.0.1:5173"]
app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=False,
    allow_methods=["*"],
    allow_headers=["*"],
    expose_headers=["*"],
)

_settings = get_settings()

# ✅ Lazy init the heavy model so the app can boot even if YOLO fails
_tracker: Tracker | None = None

def get_tracker() -> Tracker:
    global _tracker
    if _tracker is None:
        logger.info("Loading YOLO model: %s", _settings.YOLO_MODEL)
        _tracker = Tracker(_settings.YOLO_MODEL)
        logger.info("YOLO model loaded")
    return _tracker

@app.post("/process", response_model=ProcessResponse)
async def process_video(
    video: UploadFile = File(...),
    sport: SportName = Form(...),
    corners_px_json: str = Form(...),
):
    t0 = time.time()
    try:
        job_dir, job_id = temp_job_dir(_settings.TMP_DIR)
        video_path = os.path.join(job_dir, "input.mp4")
        save_upload(video.file, video_path)
        logger.info("[PROCESS] sport=%s job=%s saved=%s", sport, job_id, video_path)

        try:
            corners = json.loads(corners_px_json)
            corners_px = [(float(p["x"]), float(p["y"])) for p in corners]
            if len(corners_px) != 4:
                raise ValueError
        except Exception as e:
            logger.exception("Bad corners payload")
            raise HTTPException(400, "Invalid corners_px_json; expected 4 points") from e

        tracker = get_tracker()
        trajectories_px = tracker.track_players(video_path)
        logger.info("[PROCESS] job=%s tracks=%d", job_id, len(trajectories_px))

        two_players_px = assign_two_players(trajectories_px)
        H = compute_homography(corners_px, sport)

        players_m = {}
        for name, traj in two_players_px.items():
            if not traj:
                players_m[name] = []
                continue
            pts_px = np.array(traj, dtype=np.float32)
            pts_m = warp_points(H, pts_px)
            players_m[name] = [(float(x), float(y)) for x, y in pts_m]

        distance_m = {name: round(compute_distance_meters(seq), 2) for name, seq in players_m.items()}

        court_size = get_court_dims(sport)
        all_pts = [xy for seq in players_m.values() for xy in seq]
        heatmap_path = os.path.join(job_dir, "heatmap.png")
        make_heatmap_png(all_pts, court_size, heatmap_path)

        resp = ProcessResponse(
            job_id=job_id,
            duration_s=round(time.time() - t0, 2),
            players=list(players_m.keys()),
            distance_m=distance_m,
            heatmap_png_path=f"/jobs/{job_id}/heatmap.png",
            court_image_png_path=f"/jobs/{job_id}/heatmap.png",
            meta={"sport": sport},
        )
        logger.info("[PROCESS] job=%s done in %.2fs distances=%s", job_id, time.time()-t0, distance_m)
        return resp

    except HTTPException:
        raise
    except Exception as e:
        logger.exception("Unhandled error in /process")
        # Always return JSON so the browser shows a clear message (and CORS applies)
        return JSONResponse(status_code=500, content={"detail": f"Server error: {type(e).__name__}: {str(e)[:200]}"})

@app.get("/jobs/{job_id}/{fname}")
def get_artifact(job_id: str, fname: str):
    path = os.path.join(_settings.TMP_DIR, job_id, fname)
    if not os.path.exists(path):
        raise HTTPException(404, "Not found")
    return FileResponse(path, media_type="image/png")