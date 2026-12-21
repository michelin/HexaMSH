import json

# Sorted right after their button, and shown with their label.
RATIO_PARAMETER = "Geometry/Add/A point on a curve (ratio)"
ONE_EDGE_NODES = "Mesh/Set number of nodes on one edge"
ALL_EDGES_NODES = "Mesh/Set number of nodes on all edges"
UNTANGLE_MESH = "Mesh/Untangle mesh"
TOGGLE_SURFACE_VIEW = "View/Toggle surface view"
MESH_QUALITY_VIEW = "View/Mesh quality"
# The "Write" section, with the buttons shown under their label.
WRITE_CAD = "Write/CAD"
WRITE_MESH = "Write/Mesh"
BUTTON_LABELS = {
    WRITE_CAD: "Write CAD (STEP)",
    WRITE_MESH: "Write mesh",
    TOGGLE_SURFACE_VIEW: "Switch surface representation",
    MESH_QUALITY_VIEW: "Mesh quality",
    UNTANGLE_MESH: "Untangle mesh",
}
ONE_EDGE_NODES_PARAMETER = f"{ONE_EDGE_NODES} (nodes)"
ALL_EDGES_NODES_PARAMETER = f"{ALL_EDGES_NODES} (nodes)"

# Each button sets "ONELAB/Action" to its own name when clicked (Macro "Action").
# No "Aspect": ONELAB then gives the button the whole row (an "Aspect" button only
# gets half of it), drawn flat, so it is tinted with "Highlight" to look like one.
BUTTONS = [
    "Geometry/ Undo previous action",  # the space sorts it first in its section
    "Geometry/Heal/ CAD",
    "Geometry/Heal/ Surfaces",
    "Geometry/Add/A point on a curve",
    "Geometry/Add/A surface by curve loop",
    "Geometry/Add/A surface by point loop",
    "Geometry/Split/A surface by a curve",
    "Geometry/Add/A volume between two surfaces",
    "Geometry/Project/A point on a curve",
    "Geometry/Project/A surface on a surface",
    "Geometry/Split/By an infinite plane (3 points)",
    "Geometry/Split/By a finite plane (4 points)",
    "Geometry/Split/By a point loop",
    "Geometry/Split/A triangle surface",
    "Geometry/Split/A wedge volume",
    "Geometry/Remove/Surfaces",
    "Geometry/Remove/Curves",
    "Geometry/Remove/All orphan curves",
    "Geometry/Remove/All duplicates",
    "Geometry/Merge/Two Curves",
    "Geometry/Merge/Two Surfaces",
    "View/Show all volumes",
    "View/Hide all meshable volumes",
    "View/Hide all non-meshable volumes",
    "View/Hide volumes by selecting a surface",
    TOGGLE_SURFACE_VIEW,
    MESH_QUALITY_VIEW,
    ONE_EDGE_NODES,
    ALL_EDGES_NODES,
]

IDLE_COLOR = "LightSkyBlue"
ACTIVE_COLOR = "DarkGreen"


def button_parameter(name, color=IDLE_COLOR, visible=True):
    """Return the ONELAB definition of the button `name`, tinted with `color`."""
    parameter = {
        "type": "string",
        "name": name,
        "values": [name],
        "visible": visible,
        "attributes": {"Macro": "Action", "Highlight": color},
    }
    if name in BUTTON_LABELS:
        parameter["label"] = BUTTON_LABELS[name]
    return parameter


GUI_PARAMETERS = json.dumps(
    [button_parameter(name) for name in BUTTONS]
    + [button_parameter(WRITE_CAD)]
    # shown once the CAD is meshed
    + [button_parameter(WRITE_MESH, visible=False)]
    + [button_parameter(UNTANGLE_MESH, visible=False)]
    + [
        {
            "type": "number",
            "name": RATIO_PARAMETER,
            "label": "point ratio",
            "help": "Position of the new point on the curve, from 0 to 1",
            "values": [0.5],
            "min": 0,
            "max": 1,
            "step": 0.1,
        },
        {
            "type": "number",
            "name": ONE_EDGE_NODES_PARAMETER,
            "label": "number of nodes",
            "help": "Number of nodes set on the selected edges",
            "values": [5],
            "min": 1,
            "max": 100,
            "step": 1,
        },
        {
            "type": "number",
            "name": ALL_EDGES_NODES_PARAMETER,
            "label": "number of nodes",
            "help": "Number of nodes set on all the edges",
            "values": [5],
            "min": 1,
            "max": 100,
            "step": 1,
        },
        {
            "type": "string",
            "name": "ONELAB/Button",
            "values": ["Mesh CAD", "Write mesh"],
            "visible": False,
        },
    ]
)
