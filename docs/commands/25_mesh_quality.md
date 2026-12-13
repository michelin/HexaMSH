---
title: Mesh quality
---

Displays the generated mesh using element-quality fields.

### What it does

The **Mesh quality** button is available in the ONELAB **View** section after a
mesh has been generated. Each click cycles through:

1. **angleShape**: angular distortion compared with the ideal element shape.
2. **Scaled Jacobian** (`minSJ`): minimum sampled scaled Jacobian, useful for
   detecting inverted, collapsed, or strongly distorted elements.
3. **maxEdge/minEdge**: maximum-to-minimum edge-length ratio, useful for
   identifying elongated elements.
4. Normal view.

While a quality view is active, geometry and conventional mesh edges and faces
are hidden so that the element colors remain easy to inspect.

### Output

- A Gmsh post-processing view containing one quality value per element.
- A color scale for the selected quality criterion.
- The normal geometry and mesh display after the fourth click.

### Notes

- `angleShape` and `minSJ` describe distortion, but do not directly measure
  element elongation.
- `maxEdge/minEdge` equals 1 for equal-length edges and increases for elongated
  elements.
- The view uses 3D volume elements when they exist, otherwise it uses 2D mesh
  elements.
