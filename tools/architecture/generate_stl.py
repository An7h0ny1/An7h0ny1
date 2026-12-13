
#!/usr/bin/env python3
"""Generate a compact 3D STL model from the CIP architecture inventory."""

import argparse
import json
import math
from pathlib import Path


def cross(a, b, c):
    u = (b[0] - a[0], b[1] - a[1], b[2] - a[2])
    v = (c[0] - a[0], c[1] - a[1], c[2] - a[2])
    n = (
        u[1] * v[2] - u[2] * v[1],
        u[2] * v[0] - u[0] * v[2],
        u[0] * v[1] - u[1] * v[0],
    )
    length = math.sqrt(sum(x * x for x in n))
    if length == 0:
        return (0.0, 0.0, 0.0)
    return tuple(x / length for x in n)


def quad(a, b, c, d):
    return [(a, b, c), (a, c, d)]


def box(x, y, width, depth, height):
    x0, x1 = x - width / 2, x + width / 2
    y0, y1 = y - depth / 2, y + depth / 2
    z0, z1 = 0.0, height

    p = [
        (x0, y0, z0), (x1, y0, z0),
        (x1, y1, z0), (x0, y1, z0),
        (x0, y0, z1), (x1, y0, z1),
        (x1, y1, z1), (x0, y1, z1),
    ]

    faces = [
        (0, 3, 2, 1), (4, 5, 6, 7),
        (0, 1, 5, 4), (1, 2, 6, 5),
        (2, 3, 7, 6), (3, 0, 4, 7),
    ]

    triangles = []
    for face in faces:
        a, b, c, d = (p[i] for i in face)
        triangles.extend(quad(a, b, c, d))
    return triangles


def beam(start, end, width=1.4, z0=1.5, z1=2.8):
    dx, dy = end[0] - start[0], end[1] - start[1]
    length = math.hypot(dx, dy)
    if length < 0.001:
        return []

    px = -dy / length * width / 2
    py = dx / length * width / 2

    a = (start[0] + px, start[1] + py, z0)
    b = (end[0] + px, end[1] + py, z0)
    c = (end[0] - px, end[1] - py, z0)
    d = (start[0] - px, start[1] - py, z0)

    at = (a[0], a[1], z1)
    bt = (b[0], b[1], z1)
    ct = (c[0], c[1], z1)
    dt = (d[0], d[1], z1)

    triangles = []
    for face in [
        (a, d, c, b), (at, bt, ct, dt),
        (a, b, bt, at), (b, c, ct, bt),
        (c, d, dt, ct), (d, a, at, dt),
    ]:
        triangles.extend(quad(*face))
    return triangles


def render_stl(data):
    packages = sorted(data["java_files_by_package"].items())
    if not packages:
        raise ValueError("The inventory contains no Java packages.")

    count = len(packages)
    radius = max(35.0, count * 7.0)
    half = 8.0
    positions = {}

    for index, (name, files) in enumerate(packages):
        angle = 2 * math.pi * index / count - math.pi / 2
        positions[name] = (
            radius * math.cos(angle),
            radius * math.sin(angle),
        )

    triangles = []

    # Each package is a column; height represents Java file count.
    for name, files in packages:
        x, y = positions[name]
        height = 8.0 + files * 0.65
        triangles.extend(box(x, y, 16.0, 16.0, height))

    # Each beam represents static import declarations.
    for edge in data.get("internal_imports", []):
        source = edge["source"]
        target = edge["target"]

        if source not in positions or target not in positions:
            continue

        sx, sy = positions[source]
        tx, ty = positions[target]
        dx, dy = tx - sx, ty - sy
        scale = half / max(abs(dx), abs(dy), 0.001)

        start = (sx + dx * scale, sy + dy * scale)
        end = (tx - dx * scale, ty - dy * scale)

        triangles.extend(beam(start, end))

    lines = ["solid CIP_Architecture"]

    for a, b, c in triangles:
        nx, ny, nz = cross(a, b, c)
        lines.append(f"  facet normal {nx:.5f} {ny:.5f} {nz:.5f}")
        lines.append("    outer loop")
        for x, y, z in (a, b, c):
            lines.append(f"      vertex {x:.3f} {y:.3f} {z:.3f}")
        lines.append("    endloop")
        lines.append("  endfacet")

    lines.append("endsolid CIP_Architecture")
    return "\n".join(lines) + "\n"


def render_markdown(data, stl):
    packages = sorted(data["java_files_by_package"].items())
    legend = "\n".join(
        f"- **{index}. {name}** — {files} Java files"
        for index, (name, files) in enumerate(packages, 1)
    )

    return (
        "### CIP · 3D architecture\n\n"
        "Generated from the Java package and static import inventory. "
        "Columns represent packages; column height represents Java file "
        "count; connecting beams represent static import dependencies. "
        "This is not a runtime call graph.\n\n"
        f"{legend}\n\n"
        "```stl\n"
        f"{stl}"
        "```\n"
    )


def update_readme(readme_path, fragment):
    start_marker = "<!-- CIP-3D-START -->"
    end_marker = "<!-- CIP-3D-END -->"

    content = readme_path.read_text(encoding="utf-8")

    if content.count(start_marker) != 1 or content.count(end_marker) != 1:
        raise ValueError(
            "README must contain exactly one CIP-3D-START and "
            "one CIP-3D-END marker."
        )

    before, remainder = content.split(start_marker, 1)
    _, after = remainder.split(end_marker, 1)

    updated = before + start_marker + "\n\n" + fragment + "\n" + end_marker + after
    readme_path.write_text(updated, encoding="utf-8")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("inventory", type=Path)
    parser.add_argument("--output", type=Path, required=True)
    parser.add_argument("--readme", type=Path)
    args = parser.parse_args()

    data = json.loads(args.inventory.read_text(encoding="utf-8"))
    stl = render_stl(data)

    args.output.mkdir(parents=True, exist_ok=True)

    (args.output / "cip-architecture.stl").write_text(
        stl, encoding="utf-8"
    )

    fragment = render_markdown(data, stl)
    (args.output / "cip-architecture-3d.md").write_text(
        fragment, encoding="utf-8"
    )

    if args.readme:
        update_readme(args.readme, fragment)

    print(f"Generated {len(data['java_files_by_package'])} package columns.")
    print(f"Generated {len(data.get('internal_imports', []))} dependency beams.")
    print(f"STL size: {len(stl.encode('utf-8'))} bytes.")


if __name__ == "__main__":
    main()
