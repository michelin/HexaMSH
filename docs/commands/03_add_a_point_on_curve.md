---
title: Add a point on a curve
---

Adds one point on each selected curve at a given ratio.

### Keyboard shortcut

- `X`

### What it does

Use this command to insert point(s) on selected curve(s).
The point location is controlled by the GUI ratio parameter `Geometry/Add/A point on a curve (ratio)` in `[0, 1]`.
The ratio can now be adapted internally before geometry fragmentation to keep point insertion valid on impacted topology. The ratio can be adjusted in ONELAB while the preview is displayed; press `Enter` to validate the point(s) position or `q` to cancel.

### Inputs

- **1. Ratio**: normalized position on each selected curve (`0` at one end, `1` at the other end).
- **2. Curves**: one or more curves to process.

### Output

- A new point is added on each selected curve.
- The ratio may be adjusted before fragmentation when required by topology updates.
- Impacted surfaces are fragmented when needed to keep topology consistent.

### Basic usage

Click the `Geometry/Add/A point on a curve` button, select one or more curves, then adjust `Geometry/Add/A point on a curve (ratio)` while previewing.
If needed, the command adapts the ratio before fragmenting geometry and creating the final point(s).


<figure markdown="span">
![AddPoint](../images/AddPointMidCurve.png){width="300"}
</figure>

<figure markdown="span">
![AddedPoint](../images/AddedPointMidCurve.png){width="300"}
</figure>

### Notes

- A ratio of `0.5` corresponds to the midpoint along the chosen curve orientation.
- Selecting several curves applies the same ratio to all of them.
- In cases with topology changes, the effective insertion ratio can differ slightly from the requested value because it is adapted before fragmentation.
