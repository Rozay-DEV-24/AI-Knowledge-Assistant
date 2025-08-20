import numpy as np
from app.processors.court import compute_homography, warp_points

def test_homography_smoke():
    corners = [(0,0),(10,0),(10,10),(0,10)]
    H = compute_homography(corners, "padel")
    pts = np.array([[5,5]], dtype=np.float32)
    out = warp_points(H, pts)[0]
    assert out.shape == (2,)
