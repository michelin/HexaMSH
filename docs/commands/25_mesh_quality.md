---
title: Mesh quality
---

Displays the generated mesh using element-quality fields.

### What it does

The **Mesh quality** button is available in the ONELAB **View** section after a
mesh has been generated. Each click cycles through:

1. **angleShape**: angular distortion compared with the ideal element shape.
2. **Jacobian determinant ratio** (`minDetJac / maxDetJac`): normalized
   variation of the Jacobian determinant within each element, close to ICEM CFD
   Determinant. The ideal value is 1; values close to 0 indicate strong
   deformation or an inverted/degenerate element. Negative values indicate
   inversion or orientation reversal. The color scale is saturated between
   the observed minimum and maximum ratios, always constrained to `[-1, 1]`.
3. **maxEdge/minEdge**: maximum-to-minimum edge-length ratio, useful for
   identifying elongated elements.
4. Normal view.

While a quality view is active, geometry and conventional mesh edges and faces
are hidden so that the element colors remain easy to inspect.

### Optional mesh untangling

After 3D mesh generation, the **Untangle mesh** button is available in the
**Mesh** section. It applies Gmsh `UntangleMeshGeometry` once to improve the
existing mesh without changing transfinite constraints or node counts.

- A first click enables untangling.
- The button becomes active while untangling is enabled.
- A second click regenerates the baseline mesh and removes the untangling option.
- The selected state is recorded in `replay.py` and replayed at the same point.

### Output

- A Gmsh post-processing view containing one quality value per element.
- A color scale for the selected quality criterion.
- The normal geometry and mesh display after the fourth click.

### Notes

- `angleShape` and the Jacobian determinant ratio describe shape distortion,
  but do not directly measure element elongation.
- `maxEdge/minEdge` equals 1 for equal-length edges and increases for elongated
  elements.
- The view uses 3D volume elements when they exist, otherwise it uses 2D mesh
  elements.
