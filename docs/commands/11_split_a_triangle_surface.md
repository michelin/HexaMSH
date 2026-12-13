---
title: Split a triangle surface
---

Splits an existing triangular surface into smaller quadrilateral surfaces.

### Keyboard shortcut

- `U`

### What it does

Use this command to split a triangular surface by inserting:
- a split point at the midpoint of each edge,
- a central point at the barycenter of these split points.

When the selected surface has between 4 and 6 boundary points, the command
reuses its existing topology. Select the existing midpoint points:
- 1 midpoint for 4 boundary points,
- 2 midpoints for 5 boundary points,
- 3 midpoints for 6 boundary points.

The original triangle is replaced by new quadrilateral surfaces sharing the new split topology.

<figure markdown="span">
![wedgebefore](../images/wedge.png){width="300"}
</figure>

<figure markdown="span">
![wedgeafter](../images/wedge_with_triangle.png){width="300"}
</figure>

### Inputs

- **1. Triangle surface**: the target surface to split.
- **2–4. Midpoint points**: required when the boundary contains 4 to 6 points.
  Select 1, 2, or 3 existing points respectively.

### Output

- The selected triangular surface is split into multiple quadrilateral surfaces.
- Required internal curves/edges are created automatically.
- Topology is updated so the new surfaces remain connected to neighboring entities.
- Invalid split attempts are rejected (for example, non-triangle targets or invalid split location).

### Basic usage

Run the triangle-splitting command from the GUI, then select a triangular
surface. If it contains 4 to 6 boundary points, select 1 to 3 existing midpoint
points as prompted.

### Notes

- A regular triangle is split automatically by generating one point on each edge.
- A triangle already divided into 4 to 6 boundary points requires an explicit
  selection of its existing midpoint points (1, 2, or 3 respectively).
- This operation is useful for ensuring valid blocking, since triangles are not well suited to transfinite strategies.
