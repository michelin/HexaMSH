import ctypes
import os
import subprocess
import sys
from contextlib import contextmanager
from ctypes import wintypes
from threading import Event, Thread
from time import monotonic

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
_interrupt_requested = Event()
_repeat_action = None
_pending_seen = None
_via_hotkey = False
ACTION_PREFIXES = ("Geometry/", "View/", "Mesh/", "Write/")
# Keys Gmsh reads during a selection: 'e' ends it, 'q' aborts it (hexamsh aborts
# with 'esc', which is turned into 'q' for Gmsh).
_SELECTION_KEYS = {"e", "q"}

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


def is_action_pending():
    """Return whether another action was requested (button or shortcut)."""
    global _pending_seen  # pylint: disable=global-statement
    if _interrupt_requested.is_set():
        return True
    try:
        action = gonelab.getString("ONELAB/Action")
    except Exception:  # pylint: disable=broad-exception-caught
        return False
    pending = bool(action) and action[0].startswith(ACTION_PREFIXES)
    if pending and _pending_seen is None:
        _pending_seen = monotonic()
    return pending


def take_pending_request():
    """Return (click time, requested by shortcut) of the pending action and reset."""
    global _pending_seen, _via_hotkey  # pylint: disable=global-statement
    request = (_pending_seen if _pending_seen is not None else monotonic(), _via_hotkey)
    _pending_seen = None
    _via_hotkey = False
    return request


def get_repeat_action():
    """Return the action repeated in loop mode, if any."""
    return _repeat_action


def start_repeat(action):
    """Keep proposing `action` once it is done."""
    global _repeat_action  # pylint: disable=global-statement
    _repeat_action = action


def stop_repeat():
    """Leave the loop mode."""
    global _repeat_action  # pylint: disable=global-statement
    _repeat_action = None


def clear_interrupt():
    """Forget shortcut requests made before the current action started."""
    _interrupt_requested.clear()


def _cancel_selection_on_action(stop):
    """Abort the running selection as soon as another action or 'esc' is requested.

    Gmsh only aborts a selection on 'q', which is sent on its behalf.
    """
    while not stop.wait(0.05):
        if is_action_pending():
            if keyboard is not None and not stop.is_set():
                keyboard.send("q")
            return


@contextmanager
def selecting_entities():
    """Mark the duration of an interactive Gmsh entity selection.

    Clicking another ONELAB action button or pressing an action shortcut
    meanwhile cancels the selection, so that the main loop can run the new action.
    """
    stop = Event()
    _selection_in_progress.set()
    Thread(target=_cancel_selection_on_action, args=(stop,), daemon=True).start()
    try:
        yield
    finally:
        stop.set()
        _selection_in_progress.clear()


def _trigger_action(action):
    """Request a ONELAB button action, as if its button had been clicked."""
    global _via_hotkey  # pylint: disable=global-statement
    _via_hotkey = True
    gonelab.setString("ONELAB/Action", [action])


def _add_hotkey(hotkey, callback, interrupts=True, in_selection=None):
    """Register a hotkey that only runs while the Gmsh window is focused.

    An action hotkey (`interrupts`) also cancels the running selection. During a
    selection (`in_selection`), only action hotkeys that do not collide with a
    selection key run, unless told otherwise.
    """
    global keyboard  # pylint: disable=global-statement

    if keyboard is None:
        return None

    if in_selection is None:
        in_selection = interrupts and hotkey not in _SELECTION_KEYS

    def callback_if_focused():
        if not is_gmsh_focused():
            return
        if is_selection_in_progress() and not in_selection:
            return
        callback()
        if interrupts:
            _interrupt_requested.set()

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
    lambda: _trigger_action("Geometry/ Undo previous action"),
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
    lambda: _trigger_action("Geometry/Split/By a point loop"),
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
    lambda: _trigger_action("Geometry/Split/By an infinite plane (3 points)"),
)
_add_hotkey(
    "k",
    lambda: _trigger_action("Geometry/Split/By a finite plane (4 points)"),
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
    lambda: _trigger_action("Mesh/Set number of nodes on one edge"),
)


_add_hotkey("alt+t", toggleSurfaceTypeCommand, interrupts=False)


def _stop_loop_and_cancel():
    """Leave the loop mode and cancel the running selection, if any."""
    stop_repeat()
    _interrupt_requested.set()


_add_hotkey("esc", _stop_loop_and_cancel, interrupts=False, in_selection=True)
