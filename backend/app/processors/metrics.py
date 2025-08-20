from typing import Dict, List, Tuple
import numpy as np

def compute_distance_meters(traj_xy_m: List[Tuple[float, float]]) -> float:
    if len(traj_xy_m) < 2:
        return 0.0
    pts = np.array(traj_xy_m, dtype=np.float32)
    diffs = np.diff(pts, axis=0)
    seg = np.linalg.norm(diffs, axis=1)
    return float(seg.sum())

def assign_two_players(trajectories_px: Dict[int, List[Tuple[float, float]]]) -> Dict[str, List[Tuple[float,float]]]:
    items = sorted(trajectories_px.items(), key=lambda kv: len(kv[1]), reverse=True)
    top = items[:2]
    mapped = {"P1": top[0][1] if len(top)>0 else [],
              "P2": top[1][1] if len(top)>1 else []}
    return mapped
