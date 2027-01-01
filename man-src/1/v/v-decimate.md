---
title: "v.decimate(1)"
name: "v-decimate"
section: "1"
letter: "v"
url: "/docs/linux/man/1-v-decimate/"
description: "v.decimate – Decimates a point cloud Copies points from one vector to another while applying different decimations"
---

<p><i></i><b>v.decimate</b> - Decimates a point cloud <br/> Copies points from one vector to another while applying different decimations</p> <h2>KEYWORDS</h2>
<p>vector, LIDAR, generalization, decimation, extract, select, points, level1</p> <h2>SYNOPSIS</h2>
<p>v.decimate v.decimate --help v.decimate [-gfczxbt] input=name [layer=string] output=name [zrange=min,max] [cats=range] [skip=integer] [preserve=integer] [offset=integer] [limit=integer] [zdiff=float] [cell_limit=integer] [--overwrite] [--help] [--verbose] [--quiet] [--ui]</p><h3>Flags:</h3><dl> 
<dt><b>-g</b></dt> 
<dd>Apply grid-based decimation</dd> 
<dt><b>-f</b></dt> 
<dd>Use only first point in grid cell during grid-based decimation</dd> 
<dt><b>-c</b></dt> 
<dd>Only one point per cat in grid cell</dd> 
<dt><b>-z</b></dt> 
<dd>Use z in grid decimation</dd> 
<dt><b>-x</b></dt> 
<dd>Store only the coordinates, throw away categories <br/> Do not story any categories even if they are present in input data</dd> 
<dt><b>-b</b></dt> 
<dd>Do not build topology <br/> Advantageous when handling a large number of points</dd> 
<dt><b>-t</b></dt> 
<dd>Do not create attribute table</dd> 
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
<dd>Name of input vector map <br/> Or data source for direct OGR access</dd> 
<dt><b>layer</b>=<i>string</i></dt> 
<dd>Layer number or name (’-1’ for all layers) <br/> A single vector map can be connected to multiple database tables. This number determines which table to use. When used with direct OGR access this is the layer name. <br/> Default: <i>-1</i></dd> 
<dt><b>output</b>=<i>name</i> <b>[required]</b></dt> 
<dd>Name for output vector map</dd> 
<dt><b>zrange</b>=<i>min,max</i></dt> 
<dd>Filter range for z data (min,max)</dd> 
<dt><b>cats</b>=<i>range</i></dt> 
<dd>Category values <br/> Example: 1,3,7-9,13</dd> 
<dt><b>skip</b>=<i>integer</i></dt> 
<dd>Throw away every n-th point <br/> For example, 5 will import 80 percent of points. If not specified, all points are copied</dd> 
<dt><b>preserve</b>=<i>integer</i></dt> 
<dd>Preserve only every n-th point <br/> For example, 4 will import 25 percent of points. If not specified, all points are copied</dd> 
<dt><b>offset</b>=<i>integer</i></dt> 
<dd>Skip first n points <br/> Skips the given number of points at the beginning.</dd> 
<dt><b>limit</b>=<i>integer</i></dt> 
<dd>Copy only n points <br/> Copies only the given number of points</dd> 
<dt><b>zdiff</b>=<i>float</i></dt> 
<dd>Minimal difference of z values <br/> Minimal difference between z values in grid-based decimation</dd> 
<dt><b>cell_limit</b>=<i>integer</i></dt> 
<dd>Preserve only n points per grid cell <br/> Preserves only the given number of points per grid cell in grid-based decimation</dd>
</dl><h2>DESCRIPTION</h2>
<p><i>v.decimate</i> reduces number of points in the input vector map and copies them over to the output vector map. Different point decimation techniques can be applied to reduce the number of points.</p>
<p>Two main decimation techniques are:</p> <ul> <li>count-based decimation (<b>skip</b>, <b>preserve</b>, <b>offset</b> and <b>limit</b> options)</li> <li>grid-based decimation (<b>-g</b> flag)</li>
</ul> <p>The grid-based decimation will remove points based on:</p> <ul> <li>similar z coordinates (<b>-z</b> flag and <b>zdiff</b> option)</li> <li>same categories (<b>-c</b> flag)</li> <li>count of points (<b>-f</b> flag and <b>cell_limit</b> option)</li>
</ul> <p>The grid-based decimation is currently using a 2D grid, so the points are placed and compared within this 2D grid. The comparison can happen using z coordinates or categories. Note that although the grid is only 2D, the module works with 3D points.</p>
<p>The grid-based decimation extent and resolution depend on the current computational region as set by <i>g.region</i>. As a consequence, the output is limited only to computational region in this case.</p>
<p>TODO: Currently, any output is limited by the region.</p>
<p>The count-based decimation result highly depends on how the data are ordered in the input. This applies especially to <b>offset</b> and <b>limit</b> options where the resulting shape and densities can be surprising. The options <b>skip</b> and <b>preserve</b> are influenced by order of points in a similar way but they usually keep relative density of points (which may or may not be desired). On the other hand, the grid-based decimation will generally result in more even density of output points (see Figure 1).</p>
<p>Besides decimation, point count can be reduced by applying different selections or filters, these are:</p> <ul> <li>selection by category (<b>cats</b> option)</li> <li>selection by z values (<b>zrange</b> option)</li>
</ul> <h2>NOTES</h2>
<p>The grid-based decimation requires all points which will be saved in output to fit into the computer’s memory (RAM). It is advantageous to have the region only in the area with the points, otherwise unnecessary memory is allocated. Higher (finer) resolutions and higher amount of preserved points per cell require more memory. The count-based decimation has no limitation regarding the available memory.</p>
<p>Significant speed up can be gained using <b>-b</b> flag which disables building of topology for the output vector map. This may limit the use of the vector map by some modules, but for example, this module works without topology as well.</p> <h2>EXAMPLES</h2>
<p>Keep only every forth point, throw away the rest: <br/>
</p>
<pre>v.decimate input=points_all output=points_decimated_every_4 preserve=4
</pre>
<p>Keep only points within a grid cell (given by the current computational region) which has unique categories (e.g. LIDAR classes): <br/>
</p>
<pre>v.decimate input=points_all output=points_decimated_unique_cats layer=1 -g -c
</pre>
<p><i></i> <i>Figure 1: Comparison of original points, decimation result</i> <i>with every forth point preserved, and grid-based decimation</i> <i>result with points with unique categories in each grid cell</i> <i></i></p>
<p>Keep only points with category 2 and keep only approximately 80% of the points: <br/>
</p>
<pre>v.decimate input=points_all output=points_decimated_ skip=5 cats=2 layer=1
</pre> <h2>REFERENCES</h2> <dl> 
<dt>•</dt> 
<dd>Petras, V., Petrasova, A., Jeziorska, J., Mitasova, H. (2016). Processing UAV and LiDAR point clouds in grass GIS. The International Archives of Photogrammetry, Remote Sensing and Spatial Information Sciences, 41, 945 (DOI)</dd>
</dl> <h2>SEE ALSO</h2>
<p><i></i> <i>v.extract,</i> <i>v.outlier,</i> <i>v.select,</i> <i>v.category,</i> <i>v.build,</i> <i>v.in.pdal,</i> <i>g.region</i> <i></i></p> <h2>AUTHOR</h2>
<p>Vaclav Petras, NCSU GeoForAll Lab</p> <h2>SOURCE CODE</h2>
<p>Available at: v.decimate source code (history)</p>
<p>Latest change: Friday Apr 17 01:04:26 2026 in commit: 32a143358df26b2e518b03c7e0d79541e8d1e5b1</p>
<p>Main index | Vector index | Topics index | Keywords index | Graphical index | Full index</p>
<p>© 2003-2026 GRASS Development Team, GRASS 8.5.0 Reference Manual</p>
