---
title: Split a wedge volume
---

Splits an existing wedge (5 faces) volume into smaller hexa volumes

### Keyboard shortcut

- `I`

### What it does

Use this command to split a wedge volume (5 faces) into smaller hexa volumes by splitting one of its triangular end faces.

The operation inserts:
- a split point at the midpoint of each edge of the selected triangular face,
- a central point at the barycenter of these split points,
- and propagates the split through the wedge to create connected hexa sub-volumes.

If either triangular face already has 4, 5, or 6 boundary points, select its
existing midpoint points before continuing: 1, 2, or 3 points respectively.
The remaining midpoints are created automatically.

The original wedge topology is replaced by a refined, fully connected hexa-compatible topology.

### Inputs

- **1. Triangle surface 1 of the wedge**: the triangular start face used to drive the split.
- **2. Triangle surface 2 of the wedge**: the triangular end face used to drive the split.
- **Existing midpoint points**: for each face containing 4, 5, or 6 boundary
  points, select 1, 2, or 3 midpoint points respectively.

### Output

- The selected wedge volume is split into multiple hexa volumes.
- Required internal points, curves, surfaces, and volume interfaces are created automatically.
- Topology is updated so all generated hexa volumes remain connected to neighboring entities.
- Invalid split attempts are rejected (for example, non-wedge targets or invalid triangular face selection).

### Basic usage

Run the split wedge volume command from the GUI, then select the wedge
triangular surfaces (start and end). When prompted, select their existing
midpoint points.

### Notes

- Only wedge volumes are supported by this command.
- The driving face must be one of the wedge triangular faces.
- Missing midpoint points are created automatically; existing ones are selected
  so the current boundary topology is reused.
- This operation is useful for converting wedge regions into a hexa-friendly blocking configuration.
