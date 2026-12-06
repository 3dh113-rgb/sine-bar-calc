#!/usr/bin/env python3
"""Sine bar / sine plate geometry: angle <-> gauge-block stack height."""

from __future__ import annotations

import argparse
import math
import sys


def height_from_angle(length: float, angle_deg: float) -> float:
    """H = L * sin(θ). Length and height in the same unit."""
    if length <= 0:
        raise ValueError("sine bar length must be positive")
    if not (0.0 <= angle_deg <= 90.0):
        raise ValueError("angle must be between 0 and 90 degrees inclusive")
    return length * math.sin(math.radians(angle_deg))


def angle_from_height(length: float, height: float) -> float:
    """θ = arcsin(H / L), returned in degrees."""
    if length <= 0:
        raise ValueError("sine bar length must be positive")
    if height < 0:
        raise ValueError("height must be non-negative")
    if height > length:
        raise ValueError("height cannot exceed sine bar length (sin θ ≤ 1)")
    return math.degrees(math.asin(height / length))


def _fmt(x: float) -> str:
    return f"{x:.6g}"


def build_parser() -> argparse.ArgumentParser:
    p = argparse.ArgumentParser(
        prog="sine-bar-calc",
        description=(
            "Sine bar geometry: stack height from angle, or angle from height. "
            "Requires a calibrated sine bar and gauge blocks; this is math only."
        ),
    )
    p.add_argument(
        "--length",
        type=float,
        required=True,
        help="Sine bar center distance (same unit as height)",
    )
    g = p.add_mutually_exclusive_group(required=True)
    g.add_argument("--angle-deg", type=float, dest="angle_deg", help="Target angle in degrees")
    g.add_argument("--height", type=float, help="Gauge-block stack height")
    return p


def main(argv: list[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)
    try:
        if args.angle_deg is not None:
            h = height_from_angle(args.length, args.angle_deg)
            print(
                f"L={_fmt(args.length)}, θ={_fmt(args.angle_deg)}° "
                f"-> H={_fmt(h)}  (H = L·sin θ)"
            )
        else:
            ang = angle_from_height(args.length, args.height)
            print(
                f"L={_fmt(args.length)}, H={_fmt(args.height)} "
                f"-> θ={_fmt(ang)}°  (θ = arcsin(H/L))"
            )
        print(
            "note: geometry only — use a calibrated sine bar and gauge blocks"
        )
    except ValueError as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
