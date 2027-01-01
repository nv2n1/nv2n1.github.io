---
title: "projectionintro(1)"
name: "projectionintro"
section: "1"
letter: "p"
url: "/docs/linux/man/1-projectionintro/"
description: "projectionintro(1) Linux manual page"
---

<h2>Projections and spatial transformations in GRASS</h2> <h3>Projection management in general</h3>
<p>A GRASS project is referenced with a single projection and coordinate system (or unreferenced as XY project). When creating a new project from an existing raster or vector map using the tools available from the startup screen or the map import commands, projection and coordinate system are defined. To change the projection of maps, a new project has to be created and the desired maps have to be reprojected into it from the source project as explained below.</p> <h3>Reprojecting raster maps</h3>
<p>Rasters are reprojected using the raster projection tool <i>r.proj</i>. The tool is used in the target project to &quot;pull&quot; a map from its source project. Both projects need to have a projection defined, i.e., they cannot be XY (unprojected).</p> <h3>Raster map transformation</h3>
<p>To transform an unprojected map from a XY project into a projected project (or another XY project), a forward transformation is performed. The unreferenced map is geocoded within the XY project by defining four corner points or by seeking several ground control points (i.group, i.target, g.gui.gcp) and then transformed into the target project (i.rectify). Polynomial transformation of 1st, 2nd and 3rd order are supported.</p>
<p>A graphical user interface is provided by wxGUI.</p>
<p>To simply translate a raster map (without stretching or rotation), the r.region command can be used.</p> <h3>Vector map projections</h3>
<p>Vectors are reprojected using the vector projection tool <i>v.proj</i>. The tool is used in the target project to &quot;pull&quot; a map from its source project. Both projects need to have a projection defined, i.e., they cannot be XY (unprojected).</p> <h3>Vector map transformation</h3>
<p>To transform an unprojected map (e.g. CAD map) into projected coordinates, a forward transformation is performed. The unreferenced map is imported into the project with projection and geocoded within this project by defining four corner points or by seeking several ground control points. These points are stored into an ASCII file and then transformed within the same project (v.transform). Alternatively, v.rectify rectifies a vector by computing a coordinate transformation for each object in the vector based on the control points.</p>
<p>A graphical user interface is provided by wxGUI.</p> <h3>References</h3> <ul> <li>ASPRS Grids and Datum</li> <li>Projections Transform List (PROJ)</li> <li>Coordinate operations by PROJ (projections, conversions, transformations, pipeline operator)</li> <li>MapRef - The Collection of Map Projections and Reference Systems for Europe</li> <li>Information and Service System for European Coordinate Reference Systems - CRS</li>
</ul> <h3>See also</h3> <ul> <li>Introduction into raster data processing</li> <li>Introduction into 3D raster data (voxel) processing</li> <li>Introduction into vector data processing</li> <li>Introduction into image processing</li> <li>Introduction into temporal data processing</li> <li>Database management</li>
</ul> <h2>SOURCE CODE</h2>
<p>Available at: Projections and spatial transformations in GRASS source code (history)</p>
<p>Accessed: Friday May 08 10:38:23 2026</p>
<p>Main index | Topics index | Keywords index | Graphical index | Full index</p>
<p>© 2003-2026 GRASS Development Team, GRASS 8.5.0 Reference Manual</p>
