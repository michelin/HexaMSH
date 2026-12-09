---
title: Write CAD (STEP)
---

Writes the current CAD to a STEP file.

### What it does

Use this command to save the geometry as it stands after your edits, for instance to reuse it in another tool or to start a new study from it.

The command:

- synchronizes the OpenCASCADE model,
- writes it to `output/<study_name>.step`, in the `output` subfolder of the working directory (created if needed).

The button **Write CAD (STEP)** is in the **Write** section of the ONELAB panel and is always available.

### Inputs

None.

### Output

- A STEP file, `output/<study_name>.step`.

### Notes

- The file is written in a subfolder on purpose: HexaMSH expects a single CAD file in the working directory, and a second one next to the original would make the next run fail.
- An existing file with the same name is overwritten.
- To study the written CAD with HexaMSH, copy it out of the `output` folder into a new working directory.
