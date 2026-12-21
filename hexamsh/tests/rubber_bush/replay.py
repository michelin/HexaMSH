"""Replay script for rubber_bush test case."""

import time

start = time.time()

import gmsh

from hexamsh import hexamshcore

hexamshcore.initializeGmsh()
hexamshcore.initializeCAD()
# ===== OPERATIONS =====

# --- splitVolumeByPointLoop ---
hexamshcore.splitVolumeByPointLoop([8, 11, 33, 34])

# --- addVolumeBetweenTwoSurfaces ---
hexamshcore.addVolumeBetweenTwoSurfaces(13, 12)

# --- splitVolumeByPointLoop ---
hexamshcore.splitVolumeByPointLoop([32, 17, 1, 12, 29, 31])

# --- addPointOnCurve ---
hexamshcore.addPointOnCurve(82, ratio=0.7)
hexamshcore.addPointOnCurve(80, ratio=0.7)

# --- splitVolumeByPointLoop ---
hexamshcore.splitVolumeByPointLoop([6, 53, 54, 28])

# --- projectPointOnCurve ---
hexamshcore.projectPointOnCurve(49, 58)
hexamshcore.projectPointOnCurve(49, 25)

# --- projectPointOnCurve ---
hexamshcore.projectPointOnCurve(31, 94)
hexamshcore.projectPointOnCurve(31, 84)
hexamshcore.projectPointOnCurve(31, 44)
hexamshcore.projectPointOnCurve(31, 47)
hexamshcore.projectPointOnCurve(31, 50)
hexamshcore.projectPointOnCurve(31, 46)
hexamshcore.projectPointOnCurve(31, 39)
hexamshcore.projectPointOnCurve(31, 35)
hexamshcore.projectPointOnCurve(31, 32)
hexamshcore.projectPointOnCurve(31, 28)
hexamshcore.projectPointOnCurve(31, 19)
hexamshcore.projectPointOnCurve(31, 18)
hexamshcore.projectPointOnCurve(31, 16)

# --- splitVolumeByPointLoop ---
hexamshcore.splitVolumeByPointLoop(
    [69, 68, 67, 66, 65, 64, 63, 62, 61, 60, 59, 58, 57, 31, 49, 55, 56]
)

# --- merge2Curves ---
hexamshcore.merge2Curves(139, 140)

# --- merge2Surfaces ---
hexamshcore.merge2Surfaces(99, 8, None, None)

# --- merge2Surfaces ---
hexamshcore.merge2Surfaces(100, 10, None, None)

# --- merge2Surfaces ---
hexamshcore.merge2Surfaces(76, 6, None, None)

# --- addVolumeBetweenTwoSurfaces ---
hexamshcore.addVolumeBetweenTwoSurfaces(108, 107)

# --- addVolumeBetweenTwoSurfaces ---
hexamshcore.addVolumeBetweenTwoSurfaces(102, 109)

# --- addVolumeBetweenTwoSurfaces ---
hexamshcore.addVolumeBetweenTwoSurfaces(79, 59)

# --- addVolumeBetweenTwoSurfaces ---
hexamshcore.addVolumeBetweenTwoSurfaces(29, 124)

# --- addPointOnCurve ---
hexamshcore.addPointOnCurve(96, ratio=0.8)
hexamshcore.addPointOnCurve(150, ratio=0.8)
hexamshcore.addPointOnCurve(98, ratio=0.8)

# --- splitVolumeByPointLoop ---
hexamshcore.splitVolumeByPointLoop([3, 77, 78, 57])

# --- splitVolumeByPointLoop ---
hexamshcore.splitVolumeByPointLoop([57, 78, 79, 18])

# --- addVolumeBetweenTwoSurfaces ---
hexamshcore.addVolumeBetweenTwoSurfaces(132, 88)

# --- addVolumeBetweenTwoSurfaces ---
hexamshcore.addVolumeBetweenTwoSurfaces(145, 85)

# --- addVolumeBetweenTwoSurfaces ---
hexamshcore.addVolumeBetweenTwoSurfaces(152, 80)

# --- addVolumeBetweenTwoSurfaces ---
hexamshcore.addVolumeBetweenTwoSurfaces(159, 74)

# --- addVolumeBetweenTwoSurfaces ---
hexamshcore.addVolumeBetweenTwoSurfaces(64, 60)

# --- addVolumeBetweenTwoSurfaces ---
hexamshcore.addVolumeBetweenTwoSurfaces(139, 89)

# --- addVolumeBetweenTwoSurfaces ---
hexamshcore.addVolumeBetweenTwoSurfaces(180, 84)

# --- addVolumeBetweenTwoSurfaces ---
hexamshcore.addVolumeBetweenTwoSurfaces(185, 81)

# --- addVolumeBetweenTwoSurfaces ---
hexamshcore.addVolumeBetweenTwoSurfaces(190, 75)

# --- addVolumeBetweenTwoSurfaces ---
hexamshcore.addVolumeBetweenTwoSurfaces(65, 61)

# --- addVolumeBetweenTwoSurfaces ---
hexamshcore.addVolumeBetweenTwoSurfaces(26, 21)

# --- addVolumeBetweenTwoSurfaces ---
hexamshcore.addVolumeBetweenTwoSurfaces(27, 204)

# --- addVolumeBetweenTwoSurfaces ---
hexamshcore.addVolumeBetweenTwoSurfaces(213, 127)

# --- projectPointOnCurve ---
hexamshcore.projectPointOnCurve(50, 76)
hexamshcore.projectPointOnCurve(50, 75)
hexamshcore.projectPointOnCurve(50, 74)
hexamshcore.projectPointOnCurve(50, 68)
hexamshcore.projectPointOnCurve(50, 252)
hexamshcore.projectPointOnCurve(50, 259)
hexamshcore.projectPointOnCurve(50, 22)
hexamshcore.projectPointOnCurve(50, 266)

# --- splitVolumeByPointLoop ---
hexamshcore.splitVolumeByPointLoop(
    [22, 75, 108, 107, 106, 105, 104, 103, 102, 101, 50, 42]
)

# --- addVolumeBetweenTwoSurfaces ---
hexamshcore.addVolumeBetweenTwoSurfaces(24, 243)

# --- removeAllDuplicates ---
hexamshcore.removeDuplicates()

# --- addPointOnCurve ---
hexamshcore.addPointOnCurve(53, ratio=0.9)
hexamshcore.addPointOnCurve(299, ratio=0.9)

# --- splitSurfaceByCurve ---
nc = hexamshcore.splitSurfaceByCurve(50, 112, pattern=279)

# --- splitSurfaceByCurve ---
nc = hexamshcore.splitSurfaceByCurve(75, 113, pattern=314)

# --- splitVolumeByPointLoop ---
hexamshcore.splitVolumeByPointLoop([112, 113, 75, 50])

# --- meshCAD ---
hexamshcore.initializeMesh()

# --- setNumberOfNodesOnEdge ---
hexamshcore.setNumberOfNodesOnEdge(255, 20)


# --- setNumberOfNodesOnEdge ---
hexamshcore.setNumberOfNodesOnEdge(128, 16)


# --- setNumberOfNodesOnEdge ---
hexamshcore.setNumberOfNodesOnEdge(130, 14)


# --- setNumberOfNodesOnEdge ---
hexamshcore.setNumberOfNodesOnEdge(306, 8)


# --- setNumberOfNodesOnEdge ---
hexamshcore.setNumberOfNodesOnEdge(56, 4)


# --- setNumberOfNodesOnEdge ---
hexamshcore.setNumberOfNodesOnEdge(310, 3)
hexamshcore.setNumberOfNodesOnEdge(258, 3)
hexamshcore.setNumberOfNodesOnEdge(48, 3)
hexamshcore.setNumberOfNodesOnEdge(240, 3)
hexamshcore.setNumberOfNodesOnEdge(31, 3)
hexamshcore.setNumberOfNodesOnEdge(20, 3)


# --- setNumberOfNodesOnEdge ---
hexamshcore.setNumberOfNodesOnEdge(36, 2)
hexamshcore.setNumberOfNodesOnEdge(310, 2)


# --- setNumberOfNodesOnEdge ---
hexamshcore.setNumberOfNodesOnEdge(13, 3)


# --- setNumberOfNodesOnEdge ---
hexamshcore.setNumberOfNodesOnEdge(166, 3)


# --- setNumberOfNodesOnEdge ---
hexamshcore.setNumberOfNodesOnEdge(97, 3)


# --- setNumberOfNodesOnEdge ---
hexamshcore.setNumberOfNodesOnEdge(191, 2)


# --- setNumberOfNodesOnEdge ---
hexamshcore.setNumberOfNodesOnEdge(81, 3)


# --- finally mesh ---
hexamshcore.meshCAD(first_mesh=False)
hexamshcore.untangleMeshGeometry(True)
hexamshcore.writeMesh()

gmsh.finalize()
end = time.time()
print(f"Time elapsed: {end-start}s.")
