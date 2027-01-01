---
title: "r.grow.distance(1)"
name: "r-grow-distance"
section: "1"
letter: "r"
url: "/docs/linux/man/1-r-grow-distance/"
description: "r.grow.distance – Generates a raster map containing distances to nearest raster features and/or the value of the nearest non-null cell."
---

<p><i></i><b>r.grow.distance</b> - Generates a raster map containing distances to nearest raster features and/or the value of the nearest non-null cell.</p> <h2>KEYWORDS</h2>
<p>raster, distance, proximity</p> <h2>SYNOPSIS</h2>
<p>r.grow.distance r.grow.distance --help r.grow.distance [-mn] input=name [distance=name] [value=name] [metric=string] [minimum_distance=float] [maximum_distance=float] [--overwrite] [--help] [--verbose] [--quiet] [--ui]</p><h3>Flags:</h3><dl> 
<dt><b>-m</b></dt> 
<dd>Output distances in meters instead of map units</dd> 
<dt><b>-n</b></dt> 
<dd>Calculate distance to nearest NULL cell</dd> 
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
<dd>Name of input raster map</dd> 
<dt><b>distance</b>=<i>name</i></dt> 
<dd>Name for distance output raster map</dd> 
<dt><b>value</b>=<i>name</i></dt> 
<dd>Name for value output raster map</dd> 
<dt><b>metric</b>=<i>string</i></dt> 
<dd>Metric <br/> Options: <i>euclidean, squared, maximum, manhattan, geodesic</i> <br/> Default: <i>euclidean</i></dd> 
<dt><b>minimum_distance</b>=<i>float</i></dt> 
<dd>Minimum distance threshold</dd> 
<dt><b>maximum_distance</b>=<i>float</i></dt> 
<dd>Maximum distance threshold</dd>
</dl><h2>DESCRIPTION</h2>
<p><i>r.grow.distance</i> generates raster maps representing the distance to the nearest non-null cell in the input map and/or the value of the nearest non-null cell.</p> <h2>NOTES</h2>
<p>The flag <b>-n</b> calculates the respective pixel distances to the nearest NULL cell.</p>
<p>The user has the option of specifying five different metrics which control the geometry in which grown cells are created, (controlled by the <b>metric</b> parameter): <i>Euclidean</i>, <i>Squared</i>, <i>Manhattan</i>, <i>Maximum</i>, and <i>Geodesic</i>.</p>
<p>The <i>Euclidean distance</i> or <i>Euclidean metric</i> is the &quot;ordinary&quot; distance between two points that one would measure with a ruler, which can be proven by repeated application of the Pythagorean theorem. The formula is given by: <br/>
</p>
<pre>d(dx,dy) = sqrt(dx^2 + dy^2)
</pre><p>Cells grown using this metric would form isolines of distance that are circular from a given point, with the distance given by the <b>radius</b>.</p><p>The <i>Squared</i> metric is the <i>Euclidean</i> distance squared, i.e. it simply omits the square-root calculation. This may be faster, and is sufficient if only relative values are required.</p>
<p>The <i>Manhattan metric</i>, or <i>Taxicab geometry</i>, is a form of geometry in which the usual metric of Euclidean geometry is replaced by a new metric in which the distance between two points is the sum of the (absolute) differences of their coordinates. The name alludes to the grid layout of most streets on the island of Manhattan, which causes the shortest path a car could take between two points in the city to have length equal to the points’ distance in taxicab geometry. The formula is given by: <br/>
</p>
<pre>d(dx,dy) = abs(dx) + abs(dy)
</pre><p>where cells grown using this metric would form isolines of distance that are rhombus-shaped from a given point.</p><p>The <i>Maximum metric</i> is given by the formula <br/>
</p>
<pre>d(dx,dy) = max(abs(dx),abs(dy))
</pre><p>where the isolines of distance from a point are squares.</p><p>The <i>Geodesic metric</i> is calculated as geodesic distance, to be used only in latitude-longitude coordinate reference system. It is recommended to use it along with the <i>-m</i> flag in order to output distances in meters instead of map units.</p>
<p>If <b>minimum_distance</b> is given, all cells with a distance smaller than <b>minimum_distance</b> will be set to NULL.</p>
<p>If <b>maximum_distance</b> is given, all cells with a distance larger than <b>maximum_distance</b> will be set to NULL. The resultant output is equivalent to a buffer.</p>
<p>If both <b>minimum_distance</b> and <b>maximum_distance</b> are given, the result will be similar to a doughnut, a restricted belt for a given distance range. All cells outside this distance range will be set to NULL.</p> <h2>EXAMPLES</h2> <h3>Distance from the streams network</h3>
<p>North Carolina sample dataset: <br/>
</p>
<pre>g.region raster=streams_derived -p
r.grow.distance input=streams_derived distance=dist_from_streams
r.colors map=dist_from_streams color=rainbow
</pre><p><i>Euclidean distance from the streams network in meters (map subset)</i> <br/> <i>Euclidean distance from the streams network in meters (detail, numbers shown</i> <i>with d.rast.num)</i></p> <h3>Distance from sea in meters in latitude-longitude CRS</h3>
<pre>g.region raster=sea -p
r.grow.distance -m input=sea distance=dist_from_sea_geodetic metric=geodesic
r.colors map=dist_from_sea_geodetic color=rainbow
</pre>
<p><i>Geodesic distances to sea in meters</i></p> <h2>SEE ALSO</h2>
<p><i></i> <i>r.grow,</i> <i>r.distance,</i> <i>r.buffer,</i> <i>r.cost,</i> <i>r.patch</i> <i></i></p>
<p><i></i> <i>Wikipedia Entry:</i> <i>Euclidean Metric</i> <br/> Wikipedia Entry: Manhattan Metric </p> <h2>AUTHOR</h2>
<p>Glynn Clements</p> <h2>SOURCE CODE</h2>
<p>Available at: r.grow.distance source code (history)</p>
<p>Latest change: Saturday Oct 25 22:50:58 2025 in commit: ee87f21833475fd40805f58d1702f7d64478a27b</p>
<p>Main index | Raster index | Topics index | Keywords index | Graphical index | Full index</p>
<p>© 2003-2026 GRASS Development Team, GRASS 8.5.0 Reference Manual</p>
