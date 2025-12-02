# tests/test_conversion.py
import math
from src.euler_quat import deg_to_rad_tuple, euler_to_quaternion, quaternion_to_euler

def test_roundtrip_zero():
    r, p, y = deg_to_rad_tuple((0.0, 0.0, 0.0))
    q = euler_to_quaternion(r, p, y)
    rr, pp, yy = quaternion_to_euler(*q)
    assert abs(rr) < 1e-8 and abs(pp) < 1e-8 and abs(yy) < 1e-8

def test_roundtrip_random():
    # random-ish but fixed values
    r, p, y = deg_to_rad_tuple((30.0, -20.0, 45.0))
    q = euler_to_quaternion(r, p, y)
    rr, pp, yy = quaternion_to_euler(*q)
    # allow small numeric error
    assert abs(rr - r) < 1e-7
    assert abs(pp - p) < 1e-7
    assert abs(yy - y) < 1e-7
