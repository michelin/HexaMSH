---
title: Remove mesh
---

Removes a generated mesh while preserving the current geometry partitioning.

### What it does

Once a mesh exists, the **Mesh CAD** button changes to **Remove mesh**.
Clicking it:

- clears all generated mesh elements,
- removes the transfinite meshing rules,
- removes volumes generated for meshing,
- removes meshing and node-count operations from `replay.py`,
- closes any active mesh-quality view,
- restores the **Mesh CAD** button.

The surfaces, curves, points, and existing geometry partition remain in the
current model. They can therefore be edited or repartitioned before generating
a new mesh.

### Output

- The CAD remains available without its generated mesh.
- Geometry operations remain in `replay.py`.
- Mesh initialization, node-count changes, and final mesh generation operations
  are removed from `replay.py`.

### Notes

- The command does not replay `replay.py`, so the current partitioning is not
  reconstructed or changed.
- Reopening a replay after this action does not regenerate the removed mesh.
- Click **Mesh CAD** again after further geometry changes to create a fresh mesh.
