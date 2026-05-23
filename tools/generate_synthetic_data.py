#!/usr/bin/env python3
"""Generate deterministic synthetic demo data for solid-overlay-viewer.

The generated files are public-safe placeholders. They are created from simple
in-code geometry and do not contain real scans, real models, screenshots, or
external assets.
"""

from __future__ import annotations

import argparse
import json
import math
import random
from dataclasses import dataclass
from pathlib import Path
from typing import Iterable


DEFAULT_SEED = 20260523
DEFAULT_POINT_COUNT = 1800
DEFAULT_NOISE_SIGMA = 0.0125
DEFAULT_OUTPUT_DIR = Path("apps/viewer/public/demo")


@dataclass(frozen=True)
class Vec3:
    x: float
    y: float
    z: float

    def __add__(self, other: "Vec3") -> "Vec3":
        return Vec3(self.x + other.x, self.y + other.y, self.z + other.z)

    def __sub__(self, other: "Vec3") -> "Vec3":
        return Vec3(self.x - other.x, self.y - other.y, self.z - other.z)

    def scale(self, value: float) -> "Vec3":
        return Vec3(self.x * value, self.y * value, self.z * value)

    def as_list(self) -> list[float]:
        return [round(self.x, 6), round(self.y, 6), round(self.z, 6)]


@dataclass(frozen=True)
class Box:
    center: Vec3
    size: Vec3


BOXES = [
    Box(center=Vec3(0.0, 0.0, 0.0), size=Vec3(2.6, 1.2, 0.8)),
    Box(center=Vec3(0.55, 0.15, 0.7), size=Vec3(0.9, 0.7, 0.6)),
    Box(center=Vec3(-0.85, -0.35, 0.45), size=Vec3(0.45, 0.45, 0.7)),
]

TRANSLATION = Vec3(0.35, -0.18, 0.24)
ROTATION_DEGREES = Vec3(6.875494, -4.583662, 12.605071)


def rotation_matrix_xyz(degrees: Vec3) -> list[list[float]]:
    rx = math.radians(degrees.x)
    ry = math.radians(degrees.y)
    rz = math.radians(degrees.z)

    cx, sx = math.cos(rx), math.sin(rx)
    cy, sy = math.cos(ry), math.sin(ry)
    cz, sz = math.cos(rz), math.sin(rz)

    rot_x = [
        [1.0, 0.0, 0.0],
        [0.0, cx, -sx],
        [0.0, sx, cx],
    ]
    rot_y = [
        [cy, 0.0, sy],
        [0.0, 1.0, 0.0],
        [-sy, 0.0, cy],
    ]
    rot_z = [
        [cz, -sz, 0.0],
        [sz, cz, 0.0],
        [0.0, 0.0, 1.0],
    ]
    return multiply_3x3(multiply_3x3(rot_z, rot_y), rot_x)


def multiply_3x3(a: list[list[float]], b: list[list[float]]) -> list[list[float]]:
    return [
        [
            sum(a[row][inner] * b[inner][col] for inner in range(3))
            for col in range(3)
        ]
        for row in range(3)
    ]


def apply_transform(point: Vec3, rotation: list[list[float]], translation: Vec3) -> Vec3:
    return Vec3(
        rotation[0][0] * point.x + rotation[0][1] * point.y + rotation[0][2] * point.z + translation.x,
        rotation[1][0] * point.x + rotation[1][1] * point.y + rotation[1][2] * point.z + translation.y,
        rotation[2][0] * point.x + rotation[2][1] * point.y + rotation[2][2] * point.z + translation.z,
    )


def box_vertices(box: Box) -> list[Vec3]:
    half = box.size.scale(0.5)
    offsets = [
        Vec3(-half.x, -half.y, -half.z),
        Vec3(half.x, -half.y, -half.z),
        Vec3(half.x, half.y, -half.z),
        Vec3(-half.x, half.y, -half.z),
        Vec3(-half.x, -half.y, half.z),
        Vec3(half.x, -half.y, half.z),
        Vec3(half.x, half.y, half.z),
        Vec3(-half.x, half.y, half.z),
    ]
    return [box.center + offset for offset in offsets]


def box_triangles(box: Box) -> list[tuple[Vec3, Vec3, Vec3]]:
    vertices = box_vertices(box)
    faces = [
        (0, 2, 1), (0, 3, 2),
        (4, 5, 6), (4, 6, 7),
        (0, 1, 5), (0, 5, 4),
        (1, 2, 6), (1, 6, 5),
        (2, 3, 7), (2, 7, 6),
        (3, 0, 4), (3, 4, 7),
    ]
    return [(vertices[a], vertices[b], vertices[c]) for a, b, c in faces]


def normal_for_triangle(a: Vec3, b: Vec3, c: Vec3) -> Vec3:
    ab = b - a
    ac = c - a
    nx = ab.y * ac.z - ab.z * ac.y
    ny = ab.z * ac.x - ab.x * ac.z
    nz = ab.x * ac.y - ab.y * ac.x
    length = math.sqrt(nx * nx + ny * ny + nz * nz)
    if length == 0:
        return Vec3(0.0, 0.0, 0.0)
    return Vec3(nx / length, ny / length, nz / length)


def sample_box_surface(box: Box, rng: random.Random) -> Vec3:
    half = box.size.scale(0.5)
    x = (rng.random() - 0.5) * box.size.x
    y = (rng.random() - 0.5) * box.size.y
    z = (rng.random() - 0.5) * box.size.z
    face = rng.randrange(6)

    if face == 0:
        x = half.x
    elif face == 1:
        x = -half.x
    elif face == 2:
        y = half.y
    elif face == 3:
        y = -half.y
    elif face == 4:
        z = half.z
    else:
        z = -half.z

    return box.center + Vec3(x, y, z)


def generate_point_cloud(seed: int, point_count: int, noise_sigma: float) -> list[Vec3]:
    rng = random.Random(seed)
    rotation = rotation_matrix_xyz(ROTATION_DEGREES)
    points: list[Vec3] = []

    for index in range(point_count):
        box = BOXES[index % len(BOXES)]
        point = sample_box_surface(box, rng)
        transformed = apply_transform(point, rotation, TRANSLATION)
        noisy = Vec3(
            transformed.x + rng.gauss(0.0, noise_sigma),
            transformed.y + rng.gauss(0.0, noise_sigma),
            transformed.z + rng.gauss(0.0, noise_sigma),
        )
        points.append(noisy)

    return points


def write_ascii_stl(path: Path, boxes: Iterable[Box]) -> None:
    lines = ["solid synthetic_asymmetric_bracket"]
    for box in boxes:
        for a, b, c in box_triangles(box):
            normal = normal_for_triangle(a, b, c)
            lines.append(f"  facet normal {normal.x:.8f} {normal.y:.8f} {normal.z:.8f}")
            lines.append("    outer loop")
            lines.append(f"      vertex {a.x:.8f} {a.y:.8f} {a.z:.8f}")
            lines.append(f"      vertex {b.x:.8f} {b.y:.8f} {b.z:.8f}")
            lines.append(f"      vertex {c.x:.8f} {c.y:.8f} {c.z:.8f}")
            lines.append("    endloop")
            lines.append("  endfacet")
    lines.append("endsolid synthetic_asymmetric_bracket")
    path.write_text("\n".join(lines) + "\n", encoding="utf-8")


def write_ascii_ply(path: Path, points: list[Vec3]) -> None:
    header = [
        "ply",
        "format ascii 1.0",
        "comment synthetic data generated by tools/generate_synthetic_data.py",
        f"element vertex {len(points)}",
        "property float x",
        "property float y",
        "property float z",
        "end_header",
    ]
    rows = [f"{point.x:.8f} {point.y:.8f} {point.z:.8f}" for point in points]
    path.write_text("\n".join(header + rows) + "\n", encoding="utf-8")


def write_transform_json(path: Path, seed: int, point_count: int, noise_sigma: float) -> None:
    rotation = rotation_matrix_xyz(ROTATION_DEGREES)
    metadata = {
        "schema_version": 1,
        "dataset": "synthetic-asymmetric-bracket",
        "description": "Synthetic mesh and transformed point cloud for overlay experiments.",
        "source": "Generated in code. No real scans, real models, screenshots, videos, or external assets.",
        "seed": seed,
        "point_count": point_count,
        "noise_sigma": noise_sigma,
        "units": "arbitrary",
        "mesh_file": "synthetic_reference.stl",
        "point_cloud_file": "synthetic_point_cloud.ply",
        "translation": TRANSLATION.as_list(),
        "rotation_degrees_xyz": ROTATION_DEGREES.as_list(),
        "rotation_matrix": [
            [round(value, 9) for value in row]
            for row in rotation
        ],
        "scale": [1.0, 1.0, 1.0],
        "boxes": [
            {
                "center": box.center.as_list(),
                "size": box.size.as_list(),
            }
            for box in BOXES
        ],
        "disclaimer": (
            "Technical demonstrator data only. Not validated for production, "
            "safety-critical, industrial, regulated, or metrology use."
        ),
    }
    path.write_text(json.dumps(metadata, indent=2, sort_keys=True) + "\n", encoding="utf-8")


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Generate synthetic public-safe demo data.")
    parser.add_argument("--output-dir", type=Path, default=DEFAULT_OUTPUT_DIR)
    parser.add_argument("--seed", type=int, default=DEFAULT_SEED)
    parser.add_argument("--point-count", type=int, default=DEFAULT_POINT_COUNT)
    parser.add_argument("--noise-sigma", type=float, default=DEFAULT_NOISE_SIGMA)
    return parser.parse_args()


def main() -> None:
    args = parse_args()
    output_dir: Path = args.output_dir
    output_dir.mkdir(parents=True, exist_ok=True)

    mesh_path = output_dir / "synthetic_reference.stl"
    point_cloud_path = output_dir / "synthetic_point_cloud.ply"
    transform_path = output_dir / "synthetic_transform.json"

    points = generate_point_cloud(args.seed, args.point_count, args.noise_sigma)
    write_ascii_stl(mesh_path, BOXES)
    write_ascii_ply(point_cloud_path, points)
    write_transform_json(transform_path, args.seed, args.point_count, args.noise_sigma)

    print(f"Wrote {mesh_path}")
    print(f"Wrote {point_cloud_path}")
    print(f"Wrote {transform_path}")


if __name__ == "__main__":
    main()
