import time

start = time.time()
import gmsh

from hexamsh import hexamshcore

hexamshcore.initializeGmsh()
hexamshcore.initializeCAD()
# ===== OPERATIONS =====

# --- addVolumeBetweenTwoSurfaces ---
hexamshcore.addVolumeBetweenTwoSurfaces(1, 11)

# --- splitVolumeByPointLoop ---
hexamshcore.splitVolumeByPointLoop([10, 12, 11])

# --- projectPointOnCurve ---
hexamshcore.projectPointOnCurve(1, 13)
hexamshcore.projectPointOnCurve(1, 17)

# --- splitVolumeByPointLoop ---
hexamshcore.splitVolumeByPointLoop([17, 18, 3, 1])

# --- splitWedgeVolume ---
hexamshcore.splitWedgeVolume(
    17, 12, existing_midpoints_s1=[3], existing_midpoints_s2=[7]
)

# --- splitWedgeVolume ---
hexamshcore.splitWedgeVolume(14, 10)

# --- splitVolumeByPointLoop ---
hexamshcore.splitVolumeByPointLoop([26, 3, 21, 28])

# --- splitVolumeByPointLoop ---
hexamshcore.splitVolumeByPointLoop([20, 21, 28, 25])

# --- splitVolumeByPointLoop ---
hexamshcore.splitVolumeByPointLoop([28, 27, 19, 21])

# --- meshCAD ---
hexamshcore.initializeMesh()

# --- setNumberOfNodesOnEdge ---
hexamshcore.setNumberOfNodesOnEdge(19, 10)


# --- finally mesh ---
hexamshcore.meshCAD(first_mesh=False)
hexamshcore.writeMesh()

gmsh.finalize()

end = time.time()
print(f"Elapsed time: {end - start:.2f} seconds")
