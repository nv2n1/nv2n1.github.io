---
title: "r.random(1)"
name: "r-random"
section: "1"
letter: "r"
url: "/docs/linux/man/1-r-random/"
description: "r.random – Creates randomly placed raster cells or vector points Creates a raster map and vector point map containing randomly located cells and points."
---

<p><i></i><b>r.random</b> - Creates randomly placed raster cells or vector points <br/> Creates a raster map and vector point map containing randomly located cells and points.</p> <h2>KEYWORDS</h2>
<p>raster, sampling, vector, random, level1</p> <h2>SYNOPSIS</h2>
<p>r.random r.random --help r.random [-snzb] input=name [cover=name] npoints=number[%] [raster=name] [vector=name] [seed=integer] [--overwrite] [--help] [--verbose] [--quiet] [--ui]</p><h3>Flags:</h3><dl> 
<dt><b>-s</b></dt> 
<dd>Generate random seed (result is non-deterministic)</dd> 
<dt><b>-n</b></dt> 
<dd>Generate points also for NULL cells</dd> 
<dt><b>-z</b></dt> 
<dd>Generate vector points as 3D points <br/> Input raster values will be used for Z coordinates</dd> 
<dt><b>-b</b></dt> 
<dd>Do not build topology <br/> Do not build topology for vector points</dd> 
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
<dt><b>cover</b>=<i>name</i></dt> 
<dd>Name of cover raster map</dd> 
<dt><b>npoints</b>=<i>number[%]</i> <b>[required]</b></dt> 
<dd>The number of points (or cells) to generate <br/> The number of vector points or raster cells to generate, possibly as a percentage of number of cells</dd> 
<dt><b>raster</b>=<i>name</i></dt> 
<dd>Name for output raster map</dd> 
<dt><b>vector</b>=<i>name</i></dt> 
<dd>Name for output vector map</dd> 
<dt><b>seed</b>=<i>integer</i></dt> 
<dd>Seed value for the random number generator <br/> Using the same seed ensures identical results, while a randomly generated seed produces different outcomes in each run.</dd>
</dl><h2>DESCRIPTION</h2>
<p>The module <i>r.random</i> creates a raster map with values in random places. Alternatively, it creates random vector points at these places. Number of random cells or points can be a fixed number or a percentage of cells from the input. By default, generated cells or points will be subset of non-NULL cells of the input. Resulting raster map consists of original cell values at the selected random locations and NULL (no data) values elsewhere.</p> <h3>Placement of cells and points</h3>
<p>The module allows the user to create a raster map and/or a vector points map containing coordinates of points whose locations have been randomly determined. The module places these randomly generated vector points within the current computational region and raster mask (if any), on non-NULL raster cells in a user-specified raster map. If the user sets the <b>-n</b> flag, points will be randomly generated across all cells (even those with NULL values). Cells in the resulting raster overlap with the cells of the input raster based on the current computational region. Points in the resulting vector map are placed in cell centers of these cells.</p> <h3>Number of cells and points</h3>
<p>The user may specify the quantity of random locations to be generated either as a <i>positive integer</i> (e.g., 10), or as a <i>percentage of the raster map’s cells</i> (e.g., 10%, or 3.05%). The number of cells considered for the percentage reflects whether or not the <b>-n</b> flag was given. Options are 0-100; fractions of percent may be stated as decimals (e.g., 66.67%, or 0.05%).</p> <h3>Values</h3>
<p>The cell values and corresponding category names (if present) associated with the random point locations in the <i>input</i> map are assigned to the newly generated cells in the <i>raster</i> map. If the <b>-n</b> is specified, then a unique entry is made for the value used where the <i>input</i> was NULL. This value is at least 1 less than the smallest value in the <i>input</i> raster and is given a medium gray color.</p>
<p>If a <i>cover</i> raster map is specified, values are taken from the <i>cover</i> raster map instead of the <i>input</i> raster map. If a <i>cover</i> raster map is specified and the <i>cover</i> map contains NULL (no data) values, these points are suppressed in the resulting <i>vector</i> or <i>raster</i> map.</p> <h3>Vector output</h3>
<p>The <i>vector</i> file created by <i>r.random</i> contains vector points that represent the <i>center points</i> of the randomly generated cells. A <i>value</i> attribute contains the cell value of the <i>input</i> raster (or the assigned value when <b>-n</b> is used). If a <i>cover</i> map is additionally specified, a second column <i>covervalue</i> is populated with raster values from the <i>cover</i> map.</p>
<p>If the user sets the <b>-b</b> flag, vector points are written without topology to minimize the required resources. This is suitable input to <i>v.surf.rst</i> and other vector modules.</p> <h2>NOTES</h2>
<p>To decide on the number of points <i>r.random</i> will create, use <i>r.univar</i>, <i>g.region</i>, or <i>r.report</i>. <i>r.univar</i> is the fastest way to obtain number of non-NULL cells and NULL cells in a raster map given the current computational region and raster mask: <br/>
</p>
<pre>r.univar map=inputmap
</pre>
<p>The text output contains total number of null and non-null cells (called cells in the machine-readable shell script style output), total null cells (null_cells), and number of non-null cells (n). Alternatively, you can use the following to examine the computational region and the raster map: <br/>
</p>
<pre>g.region -p
r.report map=inputmap units=c null=&quot;*&quot; nsteps=1
</pre>
<p>To create random vector point locations within some, but not all, categories of a integer input raster map (aka CELL raster map), the user must first create a reclassified raster map of the original raster map (e.g., using the GRASS module <i>r.reclass</i>) that contains only the desired categories, and then use the reclassed raster map as input to <i>r.random</i>.</p> <h2>EXAMPLES</h2> <h3>Random 2D vector elevation points</h3>
<p>Random vector elevation points sampled from elevation map in the North Carolina sample dataset region, result stored in 2D vector map: <br/>
</p>
<pre>g.region raster=elevation -p
r.random elevation vector=elevrand n=100
v.db.select elevrand
v.univar elevrand col=value type=point
</pre> <h3>Random 3D vector elevation points</h3>
<p>Random vector elevation points sampled from elevation map in the North Carolina sample dataset region with collocated values sampled from landuse map, result stored in 3D vector map: <br/>
</p>
<pre>g.region raster=elevation -p
r.random -z elevation cover=landclass96 vector=luserand3d n=100
# data output (value: elevation, covervalue: landuse class):
v.db.select luserand3d
cat|value|covervalue
1|111.229591|5
2|71.093758|1
3|122.51075|5
4|146.17395|4
...
</pre> <h2>SEE ALSO</h2> <ul> <li><i>g.region</i> for setting the computational region and examining the total number of cells,</li> <li><i>r.reclass</i> for working only with subset of values in the raster map,</li> <li><i>v.random</i> for generating vector points without any involvement of raster data,</li> <li><i>r.random.cells</i> for generating random cells with with spatial dependence (minimal distance),</li> <li><i>r.surf.random</i> as an option for generating random cell values,</li> <li><i>v.surf.rst</i> as an option for creating a surface from sampled points.</li>
</ul> <h2>AUTHORS</h2>
<p>Dr. James Hinthorne, GIS Laboratory, Central Washington University</p>
<p>Modified for GRASS 5.0 by Eric G. Miller</p>
<p>Cover map support by Markus Neteler, 2007</p> <h2>SOURCE CODE</h2>
<p>Available at: r.random source code (history)</p>
<p>Latest change: Saturday Oct 25 22:50:58 2025 in commit: ee87f21833475fd40805f58d1702f7d64478a27b</p>
<p>Main index | Raster index | Topics index | Keywords index | Graphical index | Full index</p>
<p>© 2003-2026 GRASS Development Team, GRASS 8.5.0 Reference Manual</p>
