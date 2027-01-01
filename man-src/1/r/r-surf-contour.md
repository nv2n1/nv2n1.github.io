---
title: "r.surf.contour(1)"
name: "r-surf-contour"
section: "1"
letter: "r"
url: "/docs/linux/man/1-r-surf-contour/"
description: "r.surf.contour – Generates surface raster map from rasterized contours."
---

<p><i></i><b>r.surf.contour</b> - Generates surface raster map from rasterized contours.</p> <h2>KEYWORDS</h2>
<p>raster, surface, interpolation</p> <h2>SYNOPSIS</h2>
<p>r.surf.contour r.surf.contour --help r.surf.contour input=name output=name [--overwrite] [--help] [--verbose] [--quiet] [--ui]</p><h3>Flags:</h3><dl> 
<dt><b>--overwrite</b></dt> 
<dd>Allow output files to overwrite existing files</dd> 
<dt><b>--help</b></dt> 
<dd>Print usage summary</dd> 
<dt><b>--verbose</b></dt> 
<dd>Verbose module output</dd> 
<dt><b>--quiet</b></dt> 
<dd>Quiet module output</dd> 
<dt><b>--ui</b></dt> 
<dd>Force launching GUI dialog</dd>
</dl><h3>Parameters:</h3><dl> 
<dt><b>input</b>=<i>name</i> <b>[required]</b></dt> 
<dd>Name of input raster map containing contours</dd> 
<dt><b>output</b>=<i>name</i> <b>[required]</b></dt> 
<dd>Name for output raster map</dd>
</dl><h2>DESCRIPTION</h2>
<p><i>r.surf.contour</i> creates a raster elevation map from a rasterized contour map. Elevation values are determined using procedures similar to a manual methods. To determine the elevation of a point on a contour map, an individual might interpolate its value from those of the two nearest contour lines (uphill and downhill).</p>
<p><i>r.surf.contour</i> works in a similar way. Initially, a vector map of the contour lines is made with the elevation of each line as an attribute. When the program <i>v.to.rast</i> is run on the vector map, continuous &quot;lines&quot; of rasters containing the contour line values will be the input for <i>r.surf.contour</i>. For each cell in the input map, either the cell is a contour line cell (which is given that value), or a flood fill is generated from that spot until the fill comes to two unique values. So the <i>r.surf.contour</i> algorithm linearly interpolates between contour lines. The flood fill is not allowed to cross over the rasterized contour lines, thus ensuring that an uphill and downhill contour value will be the two values chosen. <i>r.surf.contour</i> interpolates from the uphill and downhill values by the true distance.</p> <h3>Parameters:</h3>
<dl> 
<dt><b>input=</b><i>name</i> </dt> 
<dd>Name of an existing raster map that contains a set of initial category values (i.e., some cells contain known elevation values (denoting contours) while the rest contain NULL values).</dd> 
<dt><b>output=</b><i>name</i> </dt> 
<dd>Name to be assigned to new output raster map that represents a smooth (e.g., elevation) surface generated from the known category values in the input raster map layer.</dd>
</dl>
<p>An existing mask raster map is respected for both reading <i>input</i> and writing <i>output</i>.</p> <h2>NOTES</h2>
<p><i>r.surf.contour</i> works well under the following circumstances: 1) the contour lines extend to the edge of the current region, 2) the program is run at the same resolution as that of the input map, 3) there are no disjointed contour lines, and 4) no spot elevation data BETWEEN contour lines exist. Spot elevations at the tops of hills and the bottoms of depressions, on the other hand, improve the output greatly. Violating these constraints will cause non-intuitive anomalies to appear in the output map. Run <i> r.slope.aspect</i> <i></i> on <i>r.surf.contour</i> results to locate potential anomalies.</p>
<p>The running of <i>r.surf.contour</i> is very sensitive to the resolution of rasterized vector map. If multiple contour lines go through the same raster, slight anomalies may occur. The speed of <i>r.surf.contour</i> is dependent on how far &quot;apart&quot; the contour lines are from each other (as measured in raster cells). Since a flood fill algorithm is used, the program’s running time will grow exponentially with the distance between contour lines.</p> <h2>EXAMPLE</h2>
<p>Example to create contour lines from elevation model, then recreating DEM from these contour lines along with differences analysis (North Carolina sample data set): <br/>
</p>
<pre>g.region raster=elevation -p
# get minimum elevation value
r.univar elevation
# generate vector contour lines
r.contour input=elevation output=contours_5m step=5 minlevel=50
# rasterize contour lines
v.info -c contours_5m
v.to.rast input=contours_5m output=contours_5m use=attr attribute_column=level
# generate DEM from rasterized contour lines
r.surf.contour input=contours_5m output=elevation_from_cont5m
# calculate difference map
r.mapcalc &quot;diff = elevation - elevation_from_cont5m&quot;
r.colors diff color=differences
# analyze differences statistically
r.univar diff
</pre> <h2>SEE ALSO</h2>
<p><i></i> <i>r.mapcalc,</i> <i>r.slope.aspect,</i> <i>r.surf.idw,</i> <i>wxGUI vector digitizer,</i> <i>v.surf.idw,</i> <i>v.surf.rst,</i> <i>v.to.rast</i> <i></i></p>
<p>Overview: Interpolation and Resampling in GRASS</p> <h2>AUTHOR</h2>
<p>Chuck Ehlschlaeger, U.S. Army Construction Engineering Research Laboratory</p> <h2>SOURCE CODE</h2>
<p>Available at: r.surf.contour source code (history)</p>
<p>Latest change: Friday Aug 08 09:39:19 2025 in commit: ed72c71d8580e872cd6fd345c84a15c324764465</p>
<p>Main index | Raster index | Topics index | Keywords index | Graphical index | Full index</p>
<p>© 2003-2026 GRASS Development Team, GRASS 8.5.0 Reference Manual</p>
