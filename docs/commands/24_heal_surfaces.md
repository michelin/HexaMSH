---
title: Heal surfaces
---

Removes and rebuilds all surfaces in the current CAD model from their boundary curves.

### Keyboard shortcut

- `Shift+H`

### What it does

Use **Heal surfaces** to recreate every surface using its existing curve-loop
boundaries. Before rebuilding the surfaces, the command also replaces any
B-spline curve whose sampled curvature is below `0.01` with a straight line.

### Inputs

None. The operation applies to all surfaces in the current CAD model.

### Output

- All surfaces are removed and recreated from their boundary curves.
- Nearly straight B-spline curves may be replaced by lines.

### Basic usage

Click **Geometry / Heal / Surfaces** in the ONELAB panel, or press `Shift+H`.

### Notes

Rebuilding surfaces can change the geometry and topology. Inspect the result before continuing with subsequent geometry operations.
