from app.processors.metrics import compute_distance_meters

def test_distance_simple():
    traj = [(0.0,0.0),(3.0,4.0)]
    assert compute_distance_meters(traj) == 5.0
