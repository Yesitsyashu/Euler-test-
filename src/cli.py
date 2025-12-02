# src/cli.py
"""
Simple CLI to convert:
 - Euler (deg) -> Quaternion
 - Quaternion -> Euler (deg)
Usage examples:
python src/cli.py --to quat --roll 10 --pitch 20 --yaw 30
python src/cli.py --to euler --quat 0.7071 0.0 0.7071 0.0
"""

import argparse
from . import euler_quat as eq

import sys

def main():
    parser = argparse.ArgumentParser(description="Euler <-> Quaternion converter")
    sub = parser.add_subparsers(dest='cmd', required=True)

    p1 = sub.add_parser("to_quat", help="Convert Euler (degrees) -> quaternion")
    p1.add_argument("--roll", type=float, required=True, help="roll in degrees")
    p1.add_argument("--pitch", type=float, required=True, help="pitch in degrees")
    p1.add_argument("--yaw", type=float, required=True, help="yaw in degrees")

    p2 = sub.add_parser("to_euler", help="Convert quaternion -> Euler (degrees)")
    p2.add_argument("--quat", type=float, nargs=4, metavar=('w','x','y','z'), required=True, help="w x y z")

    args = parser.parse_args()

    if args.cmd == "to_quat":
        roll, pitch, yaw = eq.deg_to_rad_tuple((args.roll, args.pitch, args.yaw))
        q = eq.euler_to_quaternion(roll, pitch, yaw)
        print("Quaternion (w, x, y, z):")
        print("{:.8f} {:.8f} {:.8f} {:.8f}".format(*q))
    elif args.cmd == "to_euler":
        w, x, y, z = args.quat
        roll, pitch, yaw = eq.quaternion_to_euler(w, x, y, z)
        print("Euler angles (degrees) roll pitch yaw:")
        print("{:.6f} {:.6f} {:.6f}".format(*eq.rad_to_deg_tuple((roll, pitch, yaw))))

if __name__ == "__main__":
    main()
