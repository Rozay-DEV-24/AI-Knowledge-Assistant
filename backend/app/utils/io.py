import os, uuid, shutil
from pathlib import Path

def ensure_dir(path: str):
    Path(path).mkdir(parents=True, exist_ok=True)

def temp_job_dir(base: str) -> str:
    jid = uuid.uuid4().hex[:12]
    d = os.path.join(base, jid)
    ensure_dir(d)
    return d, jid

def save_upload(file_obj, dest_path: str):
    with open(dest_path, "wb") as f:
        shutil.copyfileobj(file_obj, f)
