---
title: "r.grow(1)"
name: "r-grow"
section: "1"
letter: "r"
url: "/docs/linux/man/1-r-grow/"
description: "r.grow – Generates a raster map layer with contiguous areas grown by one cell."
---

<p><i></i><b>r.grow</b> - Generates a raster map layer with contiguous areas grown by one cell.</p> <h2>KEYWORDS</h2>
<p>raster, distance, proximity</p> <h2>SYNOPSIS</h2>
<p>r.grow r.grow --help r.grow [-m] input=name output=name [radius=float] [metric=string] [old=integer] [new=integer] [nprocs=integer] [--overwrite] [--help] [--verbose] [--quiet] [--ui]</p><h3>Flags:</h3><dl> 
<dt><b>-m</b></dt> 
<dd>Radius is in map units rather than cells</dd> 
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
<dt><b>output</b>=<i>name</i> <b>[required]</b></dt> 
<dd>Name for output raster map</dd> 
<dt><b>radius</b>=<i>float</i></dt> 
<dd>Radius of buffer in raster cells <br/> Default: <i>1.01</i></dd> 
<dt><b>metric</b>=<i>string</i></dt> 
<dd>Metric <br/> Options: <i>euclidean, maximum, manhattan</i> <br/> Default: <i>euclidean</i></dd> 
<dt><b>old</b>=<i>integer</i></dt> 
<dd>Value to write for input cells which are non-NULL (-1 =&gt; NULL)</dd> 
<dt><b>new</b>=<i>integer</i></dt> 
<dd>Value to write for &quot;grown&quot; cells</dd> 
<dt><b>nprocs</b>=<i>integer</i></dt> 
<dd>Number of threads for parallel computing <br/> 0: use OpenMP default; &gt;0: use nprocs; &lt;0: use MAX-nprocs <br/> Default: <i>0</i></dd>
</dl><h2>DESCRIPTION</h2>
<p><i>r.grow</i> adds cells around the perimeters of all areas in a user-specified raster map layer and stores the output in a new raster map layer. The user can use it to grow by one or more than one cell (by varying the size of the <b>radius</b> parameter), or like <i>r.buffer</i>, but with the option of preserving the original cells (similar to combining <i>r.buffer</i> and <i>r.patch</i>).</p>
<p>If <b>radius</b> is negative,<i>r.grow</i> shrinks areas by removing cells around the perimeters of all areas.</p> <h2>NOTES</h2>
<p>The user has the option of specifying three different metrics which control the geometry in which grown cells are created, (controlled by the <b>metric</b> parameter): <i>Euclidean</i>, <i>Manhattan</i>, and <i>Maximum</i>.</p>
<p>The <i>Euclidean distance</i> or <i>Euclidean metric</i> is the &quot;ordinary&quot; distance between two points that one would measure with a ruler, which can be proven by repeated application of the Pythagorean theorem. The formula is given by: <br/>
</p>
<pre>d(dx,dy) = sqrt(dx^2 + dy^2)
</pre><p>Cells grown using this metric would form isolines of distance that are circular from a given point, with the distance given by the <b>radius</b>.</p><p>The <i>Manhattan metric</i>, or <i>Taxicab geometry</i>, is a form of geometry in which the usual metric of Euclidean geometry is replaced by a new metric in which the distance between two points is the sum of the (absolute) differences of their coordinates. The name alludes to the grid layout of most streets on the island of Manhattan, which causes the shortest path a car could take between two points in the city to have length equal to the points’ distance in taxicab geometry. The formula is given by: <br/>
</p>
<pre>d(dx,dy) = abs(dx) + abs(dy)
</pre><p>where cells grown using this metric would form isolines of distance that are rhombus-shaped from a given point.</p><p>The <i>Maximum metric</i> is given by the formula <br/>
</p>
<pre>d(dx,dy) = max(abs(dx),abs(dy))
</pre><p>where the isolines of distance from a point are squares.</p><p>If there are two cells which are equal candidates to grow into an empty space, <i>r.grow</i> will choose the northernmost candidate; if there are multiple candidates with the same northing, the westernmost is chosen.</p> <h2>EXAMPLE</h2>
<p>In this example, the lakes map in the North Carolina sample dataset is buffered: <br/>
</p>
<pre>g.region raster=lakes -p
# the lake raster map pixel resolution is 10m
r.grow input=lakes output=lakes_grown_100m radius=10
</pre>
<p>Shrinking instead of growing: <br/>
</p>
<pre>g.region raster=lakes -p
# the lake raster map pixel resolution is 10m
r.grow input=lakes output=lakes_shrunk_100m radius=-10
</pre> <h2>SEE ALSO</h2>
<p><i></i> <i>r.buffer,</i> <i>r.grow.distance,</i> <i>r.patch</i> <i></i></p>
<p><i>Wikipedia Entry: Euclidean Metric</i> <br/> <i>Wikipedia Entry: Manhattan Metric</i></p> <h2>AUTHORS</h2>
<p>Marjorie Larson, U.S. Army Construction Engineering Research Laboratory</p>
<p>Glynn Clements</p> <h2>SOURCE CODE</h2>
<p>Available at: r.grow source code (history)</p>
<p>Latest change: Wednesday Dec 17 11:22:25 2025 in commit: dad9a86c2cb7835808bebaed071d3aeb6888ea87</p>
<p>Main index | Raster index | Topics index | Keywords index | Graphical index | Full index</p>
<p>© 2003-2026 GRASS Development Team, GRASS 8.5.0 Reference Manual</p>
