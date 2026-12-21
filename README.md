# HexaMSH

HexaMSH is a python library to generate structured hexahedral meshes for Finite Element Analysis.

It is based on the python API of gmsh and its GUI.

📖 Documentation: <https://opensource.michelin.io/HexaMSH/>

📦 PyPI: <https://pypi.org/project/hexamsh/>

![Generated hexahedral mesh of Workpiece 2](https://raw.githubusercontent.com/michelin/HexaMSH/main/docs/images/hexamsh.png)

> **License notice:** Users of HexaMSH must comply with the BSD-3-Clause license for the HexaMSH layer ([LICENSE](https://github.com/michelin/HexaMSH/blob/main/LICENSE)) and the GNU GPL v2-or-later license for Gmsh ([license terms](https://gmsh.info/LICENSE.txt)).

## Getting started

Install HexaMSH from PyPI (Python 3.12 required):

`pip install hexamsh`

To work from source instead, git clone the github project and run `pip install .` from its root.

Then execute

`hexamsh my_cad.stp`

where `my_cad.stp` is the step file you want to mesh (it can either be a step, stp or brep).

Please work with only one CAD file per directory, otherwise HexaMSH will complain.

## Contributing

Contributions are welcome. Please read the [Contributing Guide](https://github.com/michelin/HexaMSH/blob/main/CONTRIBUTING.md) before
opening an issue or submitting a pull request. All contributors are expected to follow
the [Code of Conduct](https://github.com/michelin/HexaMSH/blob/main/CODE_OF_CONDUCT.md).


## Release Notes

### 1.3.2

Now it is possible to mesh a prism volume (appears in yellow), internally using the setExtrudedVolume() feature.

Expose the Jacobian determinant ratio instead of the scaled Jacobian.

### 1.3.1

Improved curved wedge split

### 1.3.0

Update to Gmsh 5: 
- New UI 
- Now the undo relies on XAO temp files in TEMP dir (much faster)

### 1.2.0

Add an ONELAB **Mesh quality** button to cycle through angle shape, scaled Jacobian, and maximum-edge/minimum-edge aspect ratio visualizations. Click it again to return to the normal mesh view.

After mesh generation, replace **Mesh CAD** with **Remove mesh**. It clears the generated mesh, removes mesh constraints and generated volumes, removes mesh operations from `replay.py`, and restores the **Mesh CAD** button so geometry partitioning can continue.

### 1.1.3
Add an ONELAB **Switch surface representation** button to toggle between solid and wireframe views (`Alt+T`).

Forces Createcurve ratio based on arc-length (more generic)

Gives the possibility to select midpoints while splitting a triangle or a wedge if the points already exist

### 1.1.2
Add Heal CAD (`H`) and Heal surfaces (`Shift+H`) geometry commands, with documentation.

### 1.1.1
Force version.py

### 1.1.0
GUI actions are buttons instead of checkboxes, with a green button for the running action

Add a point on a curve: `point ratio` shown under its button, adjustable during the preview, `Enter` to validate

Set number of nodes on one edge / all edges: buttons with a `number of nodes` field

Click another button or use another shortcut to cancel the current selection and run the new action

Double-click a button to repeat its action in a loop; click it again or press `Esc` to stop

`Esc` cancels the current selection

New Write section: Write CAD (STEP) and Write mesh (after Mesh CAD) write to the `output` folder, closing the GUI also writes the mesh there

### 1.0.4
Fix shortcut issue on Linux 

Add antialiasing by default

### 1.0.3
First release

### 1.0.1 and 1.0.2 
Tests on PyPI