import ctypes
import os
import subprocess
import sys
from contextlib import contextmanager
from ctypes import wintypes
from threading import Event

import gmsh

try:
    import keyboard
except ImportError:
    keyboard = None
    print(
        "Warning : If you want to use the keyboard shortcuts, execute hexamsh with admin rights."
    )

if not gmsh.isInitialized():
    gmsh.initialize(interruptible=False)

gonelab = gmsh.onelab
goption = gmsh.option
_selection_in_progress = Event()

if os.name == "nt":
    _user32 = ctypes.WinDLL("user32", use_last_error=True)
    _user32.GetForegroundWindow.restype = wintypes.HWND
    _user32.GetWindowThreadProcessId.argtypes = (
        wintypes.HWND,
        ctypes.POINTER(wintypes.DWORD),
    )
    _user32.GetWindowThreadProcessId.restype = wintypes.DWORD


def is_gmsh_focused():
    """Return whether the foreground window belongs to this Gmsh process."""
    if os.name == "nt":
        foreground_window = _user32.GetForegroundWindow()
        if not foreground_window:
            return False

        foreground_process_id = wintypes.DWORD()
        _user32.GetWindowThreadProcessId(
            foreground_window, ctypes.byref(foreground_process_id)
        )
        return foreground_process_id.value == os.getpid()

    if sys.platform.startswith("linux"):
        if os.environ.get(
            "XDG_SESSION_TYPE", ""
        ).lower() == "wayland" or os.environ.get("WAYLAND_DISPLAY"):
            return False

        try:
            result = subprocess.run(
                ["xdotool", "getactivewindow", "getwindowpid"],
                check=True,
                capture_output=True,
                text=True,
                timeout=1,
            )
            output_lines = result.stdout.splitlines()
            return bool(output_lines) and int(output_lines[-1]) == os.getpid()
        except (OSError, subprocess.SubprocessError, ValueError):
            return False

    return True


def is_selection_in_progress():
    """Return whether an interactive Gmsh entity selection is active."""
    return _selection_in_progress.is_set()


@contextmanager
def selecting_entities():
    """Mark the duration of an interactive Gmsh entity selection."""
    _selection_in_progress.set()
    try:
        yield
    finally:
        _selection_in_progress.clear()


def _trigger_action(action):
    """Request a ONELAB button action, as if its button had been clicked."""
    gonelab.setString("ONELAB/Action", [action])


def _add_hotkey(hotkey, callback):
    """Register a hotkey that only runs while the Gmsh window is focused."""
    global keyboard

    if keyboard is None:
        return None

    def callback_if_focused():
        if is_gmsh_focused() and not is_selection_in_progress():
            callback()

    try:
        return keyboard.add_hotkey(hotkey, callback_if_focused)
    except ImportError:
        keyboard = None
        print(
            "Warning : If you want to use the keyboard shortcuts, execute hexamsh with admin rights."
        )
        return None


def toggleSurfaceTypeCommand():
    """Toggle surface rendering type between cross (0) and solid (2)."""
    current_type = int(goption.getNumber("Geometry.SurfaceType"))
    new_type = 0 if current_type == 2 else 2
    goption.setNumber("Geometry.SurfaceType", new_type)
    print(f"Info    : Geometry.SurfaceType set to {new_type}")
    return True


_add_hotkey(
    "ctrl+z",
    lambda: _trigger_action("Geometry/Undo previous action"),
)
_add_hotkey(
    "h",
    lambda: _trigger_action("Geometry/Heal/ CAD"),
)
_add_hotkey(
    "shift+h",
    lambda: _trigger_action("Geometry/Heal/ Surfaces"),
)
_add_hotkey(
    "p",
    lambda: _trigger_action("Geometry/Project/A point on a curve"),
)
_add_hotkey(
    "s",
    lambda: _trigger_action("Geometry/Project/A surface on a surface"),
)
_add_hotkey(
    "l",
    lambda: _trigger_action("Geometry/Split/A volume by a point loop"),
)
_add_hotkey(
    "u",
    lambda: _trigger_action("Geometry/Split/A triangle surface"),
)
_add_hotkey(
    "i",
    lambda: _trigger_action("Geometry/Split/A wedge volume"),
)
_add_hotkey(
    "m",
    lambda: _trigger_action("Geometry/Split/A volume by an infinite plane (3 points)"),
)
_add_hotkey(
    "k",
    lambda: _trigger_action("Geometry/Split/A volume by a finite plane (4 points)"),
)
_add_hotkey(
    "r",
    lambda: _trigger_action("Geometry/Remove/Surfaces"),
)
_add_hotkey(
    "t",
    lambda: _trigger_action("Geometry/Remove/Curves"),
)
_add_hotkey(
    "shift+t",
    lambda: _trigger_action("Geometry/Remove/All orphan curves"),
)
_add_hotkey(
    "shift+r",
    lambda: _trigger_action("Geometry/Remove/All duplicates"),
)
_add_hotkey(
    "c",
    lambda: _trigger_action("Geometry/Merge/Two Curves"),
)
_add_hotkey(
    "v",
    lambda: _trigger_action("Geometry/Merge/Two Surfaces"),
)
_add_hotkey(
    "z",
    lambda: _trigger_action("Geometry/Add/A surface by curve loop"),
)
_add_hotkey(
    "e",
    lambda: _trigger_action("Geometry/Add/A surface by point loop"),
)
_add_hotkey(
    "d",
    lambda: _trigger_action("Geometry/Add/A volume between two surfaces"),
)
_add_hotkey(
    "x",
    lambda: _trigger_action("Geometry/Add/A point on a curve"),
)
_add_hotkey(
    "y",
    lambda: _trigger_action("Geometry/Split/A surface by a curve"),
)
_add_hotkey(
    "n",
    lambda: (
        gonelab.setNumber("Mesh/Set number of nodes on /One edge", [1]),
        gonelab.setString("ONELAB/Action", ["check"]),
    ),
)


_add_hotkey("alt+t", toggleSurfaceTypeCommand)
