# src/euler_quat.py
"""
Euler <-> Quaternion conversions.

Convention:
 - Euler angles are provided as (roll, pitch, yaw) = (phi, theta, psi)
 - Rotation order: Z (yaw) then Y (pitch) then X (roll) -> intrinsic ZYX (body-fixed)
 - Quaternion format: [w, x, y, z] (scalar-first)
"""

from typing import Tuple
import numpy as np

def euler_to_quaternion(roll: float, pitch: float, yaw: float) -> Tuple[float, float, float, float]:
    """
    Convert Euler angles (radians) to quaternion (w, x, y, z).
    Order: roll (X), pitch (Y), yaw (Z) with intrinsic Z-Y-X application.
    Returns tuple (w, x, y, z)
    """
    # compute half-angles
    hr = roll / 2.0
    hp = pitch / 2.0
    hy = yaw / 2.0

    # compute sin/cos of half angles
    cr = np.cos(hr)  # cos(roll/2)
    sr = np.sin(hr)  # sin(roll/2)
    cp = np.cos(hp)
    sp = np.sin(hp)
    cy = np.cos(hy)
    sy = np.sin(hy)

    # quaternion (w, x, y, z) using ZYX (yaw-pitch-roll) composition
    # Source: standard conversion formulas
    w = cy * cp * cr + sy * sp * sr
    x = cy * cp * sr - sy * sp * cr
    y = cy * sp * cr + sy * cp * sr
    z = sy * cp * cr - cy * sp * sr

    # Normalize to guard against numeric drift
    q = np.array([w, x, y, z], dtype=float)
    q_norm = np.linalg.norm(q)
    if q_norm == 0:
        # avoid division by zero; return identity quaternion
        return (1.0, 0.0, 0.0, 0.0)
    q /= q_norm
    return tuple(q.tolist())

def quaternion_to_euler(w: float, x: float, y: float, z: float) -> Tuple[float, float, float]:
    """
    Convert quaternion (w, x, y, z) to Euler angles (roll, pitch, yaw) in radians.
    Handles singularities (gimbal lock) robustly.
    """
    # Normalize quaternion first
    q = np.array([w, x, y, z], dtype=float)
    n = np.linalg.norm(q)
    if n == 0:
        # degenerate quaternion -> return zeros
        return (0.0, 0.0, 0.0)
    q /= n
    w, x, y, z = q

    # roll (x-axis rotation)
    # formula: roll = atan2(2*(w*x + y*z), 1 - 2*(x*x + y*y))
    t0 = +2.0 * (w * x + y * z)
    t1 = +1.0 - 2.0 * (x * x + y * y)
    roll = np.arctan2(t0, t1)

    # pitch (y-axis rotation)
    # formula: pitch = asin(2*(w*y - z*x))
    t2 = +2.0 * (w * y - z * x)
    # clamp to avoid numerical errors outside [-1,1]
    t2_clamped = np.clip(t2, -1.0, 1.0)
    pitch = np.arcsin(t2_clamped)

    # yaw (z-axis rotation)
    # formula: yaw = atan2(2*(w*z + x*y), 1 - 2*(y*y + z*z))
    t3 = +2.0 * (w * z + x * y)
    t4 = +1.0 - 2.0 * (y * y + z * z)
    yaw = np.arctan2(t3, t4)

    return (roll, pitch, yaw)

# small helper to pretty-print degrees if needed
def rad_to_deg_tuple(t: Tuple[float, float, float]) -> Tuple[float, float, float]:
    return tuple(np.degrees(val) for val in t)

def deg_to_rad_tuple(t: Tuple[float, float, float]) -> Tuple[float, float, float]:
    return tuple(np.radians(val) for val in t)
