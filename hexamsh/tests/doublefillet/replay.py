import time

start = time.time()
import gmsh

from hexamsh import hexamshcore

hexamshcore.initializeGmsh()
hexamshcore.initializeCAD()
# ===== OPERATIONS =====

# --- removeSurface ---
hexamshcore.removeSurfaces([10])

# --- addSurface ---
hexamshcore.addSurfaceByCurveLoop([29, 25, 30])

# --- removeAllOrphanCurves ---
hexamshcore.removeCurves([31])

# --- splitTriangleSurface ---
hexamshcore.splitTriangleSurface(15)

# --- projectPointOnCurve ---
hexamshcore.projectPointOnCurve(20, 19)

# --- splitVolumeByPointLoop ---
hexamshcore.splitVolumeByPointLoop([20, 19, 24, 21, 16, 26])

# --- projectPointOnCurve ---
hexamshcore.projectPointOnCurve(17, 47)
hexamshcore.projectPointOnCurve(17, 3)

# --- splitVolumeByPointLoop ---
hexamshcore.splitVolumeByPointLoop([28, 1, 21, 22, 18, 17, 27])

# --- splitVolumeBy3Points ---
hexamshcore.splitVolumeBy3Points(14, 19, 18)

# --- splitWedgeVolume ---
hexamshcore.splitWedgeVolume(52, 37, existing_midpoints_s1=[22])

# --- splitWedgeVolume ---
hexamshcore.splitWedgeVolume(27, 55, existing_midpoints_s2=[23, 37])

# --- splitWedgeVolume ---
hexamshcore.splitWedgeVolume(45, 43, existing_midpoints_s1=[24, 48, 38])

# --- splitSurfaceByCurve ---
nc = hexamshcore.splitSurfaceByCurve(25, 36, pattern=None)

# --- addPointOnCurve ---
hexamshcore.addPointOnCurve(139, ratio=0.33)

# --- splitVolumeByPointLoop ---
hexamshcore.splitVolumeByPointLoop([55, 50, 24, 25])

# --- splitVolumeByPointLoop ---
hexamshcore.splitVolumeByPointLoop([55, 50, 38, 39])

# --- addSurface ---
hexamshcore.addSurfaceByPointLoop([55, 25, 22, 39])

# --- splitVolumeByPointLoop ---
hexamshcore.splitVolumeByPointLoop([49, 55, 25, 23])

# --- removeCurve ---
hexamshcore.removeCurves([140])

# --- addSurface ---
hexamshcore.addSurfaceByCurveLoop([143, 141, 124, 118])

# --- addSurface ---
hexamshcore.addSurfaceByCurveLoop([117, 143, 142, 90])

# --- addPointOnCurve ---
hexamshcore.addPointOnCurve(70, ratio=0.5)
hexamshcore.addPointOnCurve(67, ratio=0.5)
hexamshcore.addPointOnCurve(64, ratio=0.5)
hexamshcore.addPointOnCurve(60, ratio=0.5)
hexamshcore.addPointOnCurve(58, ratio=0.5)

# --- splitVolumeBy3Points ---
hexamshcore.splitVolumeBy3Points(16, 34, 33)

# --- splitVolumeBy3Points ---
hexamshcore.splitVolumeBy3Points(12, 13, 10)

# --- splitVolumeByPointLoop ---
hexamshcore.splitVolumeByPointLoop([65, 38, 40, 56])

# --- addPointOnCurve ---
hexamshcore.addPointOnCurve(165, ratio=0.5)

# --- splitVolumeByPointLoop ---
hexamshcore.splitVolumeByPointLoop([65, 56, 76, 53])

# --- addPointOnCurve ---
hexamshcore.addPointOnCurve(197, ratio=0.5)

# --- splitVolumeByPointLoop ---
hexamshcore.splitVolumeByPointLoop([56, 76, 60, 77, 59, 58, 57])

# --- projectPointOnCurve ---
hexamshcore.projectPointOnCurve(10, 157)

# --- splitVolumeBy3Points ---
hexamshcore.splitVolumeBy3Points(11, 10, 82)

# --- projectPointOnCurve ---
hexamshcore.projectPointOnCurve(44, 48)

# --- splitVolumeByPointLoop ---
hexamshcore.splitVolumeByPointLoop([44, 86, 42, 37])

# --- projectPointOnCurve ---
hexamshcore.projectPointOnCurve(46, 196)
hexamshcore.projectPointOnCurve(46, 52)

# --- splitVolumeByPointLoop ---
hexamshcore.splitVolumeByPointLoop([46, 87, 88, 51, 75, 48])

# --- meshCAD ---
hexamshcore.initializeMesh()

# --- setNumberOfNodesOnEdge ---
hexamshcore.setNumberOfNodesOnEdge(107, 2)
hexamshcore.setNumberOfNodesOnEdge(108, 2)
hexamshcore.setNumberOfNodesOnEdge(95, 2)
hexamshcore.setNumberOfNodesOnEdge(221, 2)

# --- setNumberOfNodesOnEdge ---
hexamshcore.setNumberOfNodesOnEdge(12, 6)
hexamshcore.setNumberOfNodesOnEdge(176, 6)

# --- setNumberOfNodesOnEdge ---
hexamshcore.setNumberOfNodesOnEdge(167, 8)

# --- finally mesh ---
hexamshcore.meshCAD(first_mesh=False)
hexamshcore.writeMesh()

gmsh.finalize()

end = time.time()
print(f"Elapsed time: {end - start:.2f} seconds")
