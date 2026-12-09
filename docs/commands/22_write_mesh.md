---
title: Write mesh
---

Writes the current mesh to a MSH file.

### What it does

Use this command to save the mesh at any time, without closing the Gmsh window.

The button **Write mesh** is in the **Write** section of the ONELAB panel. It appears once the CAD has been meshed with **Mesh CAD**.

The command:

- checks that all volumes are meshable (six surfaces each), and stops with a message otherwise,
- records the final meshing in the replay script,
- writes the mesh to `output/<study_name>.msh`, in the `output` subfolder of the working directory (created if needed).

### Inputs

None.

### Output

- A MSH file, `output/<study_name>.msh`.

### Notes

- Closing the Gmsh window writes the mesh to the same file, so the button is only needed to save before the end of the session.
- If the geometry or the number of nodes changed since the last meshing, the file contains the latest mesh available: mesh again before writing.
- An existing file with the same name is overwritten.
