import json

# Each button sets "ONELAB/Action" to its own name when clicked (Macro "Action").
BUTTONS = [
    "Geometry/Undo previous action",
    "Geometry/Heal/ CAD",
    "Geometry/Heal/ Surfaces",
    "Geometry/Add/A point on a curve",
    "Geometry/Add/A surface by curve loop",
    "Geometry/Add/A surface by point loop",
    "Geometry/Split/A surface by a curve",
    "Geometry/Add/A volume between two surfaces",
    "Geometry/Project/A point on a curve",
    "Geometry/Project/A surface on a surface",
    "Geometry/Split/A volume by an infinite plane (3 points)",
    "Geometry/Split/A volume by a finite plane (4 points)",
    "Geometry/Split/A volume by a point loop",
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
]

GUI_PARAMETERS = json.dumps(
    [
        {
            "type": "string",
            "name": name,
            "values": [name],
            "attributes": {"Macro": "Action", "Aspect": "Button"},
        }
        for name in BUTTONS
    ]
    + [
        {
            "type": "number",
            "name": "Geometry/Add/A point on a curve (ratio)",
            "values": [0.5],
            "min": 0,
            "max": 1,
            "step": 0.1,
        },
        {
            "type": "number",
            "name": "Mesh/Set number of nodes on /One edge",
            "values": [5],
            "min": 1,
            "max": 100,
            "step": 1,
        },
        {
            "type": "number",
            "name": "Mesh/Set number of nodes on /All edges",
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
