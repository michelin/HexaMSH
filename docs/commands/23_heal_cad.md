---
title: Heal CAD
---

Repairs the current CAD model with the OpenCASCADE shape-healing operation.

### Keyboard shortcut

- `H`

### What it does

Use **Heal CAD** to repair degenerated shapes and small geometric features in the
current model. The command temporarily exports the model to STEP, reloads it,
then asks OpenCASCADE to:

- fix degenerated shapes,
- fix small edges and faces,
- sew faces together.

It does not ask OpenCASCADE to create solids from the resulting shapes.

### Inputs

None. The operation applies to the whole current CAD model.

### Output

- The current CAD model is replaced with the healed model.

### Basic usage

Click **Geometry / Heal / CAD** in the ONELAB panel, or press `H`.

### Notes

Healing can change the CAD topology. Check the result before continuing with subsequent geometry operations.
