---
title: "r3.neighbors(1)"
name: "r3-neighbors"
section: "1"
letter: "r"
url: "/docs/linux/man/1-r3-neighbors/"
description: "r3.neighbors – Makes each voxel value a function of the values assigned to the voxels around it, and stores new voxel values in an output 3D raster map"
---

<p><i></i><b>r3.neighbors</b> - Makes each voxel value a function of the values assigned to the voxels around it, and stores new voxel values in an output 3D raster map</p> <h2>KEYWORDS</h2>
<p>raster3d, algebra, voxel, statistics, aggregation, neighbor, focal statistics, filter</p> <h2>SYNOPSIS</h2>
<p>r3.neighbors r3.neighbors --help r3.neighbors input=name output=name method=string [quantile=float] window=x,y,z [--overwrite] [--help] [--verbose] [--quiet] [--ui]</p><h3>Flags:</h3><dl> 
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
<dd>Name of input 3D raster map</dd> 
<dt><b>output</b>=<i>name</i> <b>[required]</b></dt> 
<dd>Name for output 3D raster map</dd> 
<dt><b>method</b>=<i>string</i> <b>[required]</b></dt> 
<dd>Aggregate operation <br/> Options: <i>average, median, mode, minimum, maximum, range, stddev, sum, count, variance, diversity, interspersion, quart1, quart3, perc90, quantile</i></dd> 
<dt><b>quantile</b>=<i>float</i></dt> 
<dd>Quantile to calculate for method=quantile <br/> Options: <i>0.0-1.0</i></dd> 
<dt><b>window</b>=<i>x,y,z</i> <b>[required]</b></dt> 
<dd>The size of the window in x, y and z direction, values must be odd integer numbers, eg: 3,3,3</dd>
</dl><h2>DESCRIPTION</h2>
<p><i></i><b>r3.neighbors</b> looks at each voxel in a 3D raster input map layer, and examines the values assigned to the voxel in a user-defined &quot;neighborhood&quot; around it. It outputs a new 3D raster map in which each voxel is assigned a value that is a (user-specified) function of the values in that voxel’s neighborhood. For example, each voxel in the output map might be assigned a value equal to the average of the values appearing in its 3 x 3 x 3 voxel &quot;neighborhood&quot; in the input map layer.</p> <h3>OPTIONS</h3>
<p>The user must specify the names of the 3D raster map layers to be used for <b>input</b> and <b>output</b>, the <b>method</b> used to analyze neighborhood values (i.e., the neighborhood function or operation to be performed), and the moving <b>window</b> of the neighborhood.</p>
<p><i>Neighborhood Operation Methods:</i> The <b>neighborhood</b> operators determine what new value a center voxel in a neighborhood will have after examining values inside its neighboring voxels. Each voxel in a 3D raster map layer becomes the center voxel of a neighborhood as the neighborhood window moves from voxel to voxel throughout the map layer. <i></i><b>r3.neighbors</b> can perform the following operations:</p>
<dl> 
<dt><b>average</b> </dt> 
<dd>The average value within the neighborhood.</dd> 
<dt><b>median</b> </dt> 
<dd>The value found half-way through a list of the neighborhood’s values, when these are ranged in numerical order.</dd> 
<dt><b>mode</b> </dt> 
<dd>The most frequently occurring value in the neighborhood.</dd> 
<dt><b>minimum</b> </dt> 
<dd>The minimum value within the neighborhood.</dd> 
<dt><b>maximum</b> </dt> 
<dd>The maximum value within the neighborhood.</dd> 
<dt><b>range</b> </dt> 
<dd>The range value within the neighborhood.</dd> 
<dt><b>stddev</b> </dt> 
<dd>The statistical standard deviation of values within the neighborhood.</dd> 
<dt><b>sum</b> </dt> 
<dd>The sum of values within the neighborhood.</dd> 
<dt><b>variance</b> </dt> 
<dd>The statistical variance of values within the neighborhood.</dd> 
<dt><b>diversity</b> </dt> 
<dd>The number of different values within the neighborhood.</dd> 
<dt><b>interspersion</b> </dt> 
<dd>The percentage of voxels containing values which differ from the values assigned to the center voxel in the neighborhood, plus 1.</dd>
</dl>
<p><i>Neighborhood Size:</i> The neighborhood moving <b>window</b> specifies which voxel surrounding any given voxel fall into the neighborhood for that voxel. The <b>window</b> must be three comma separated odd integers. The dimension order is: x,y,z. For example: the parameter window=3,3,3 specifies a moving window (a cube) with 27 voxel.</p> <h2>NOTES</h2>
<p>The <i></i><b>r3.neighbors</b> program works in the current geographic region. It is recommended, but not required, that the 3D resolution of the geographic region be the same as that of the 3D raster map layer.</p>
<p><i></i><b>r3.neighbors</b> doesn’t propagate NULLs, but computes the aggregation over the non-NULL voxels in the neighborhood.</p> <h2>SEE ALSO</h2>
<p><i></i> <i>g.region,</i> <i>r.neighbors,</i> <i>r3.mapcalc,</i> <i>r3.stats,</i> <i>r3.support</i> <i></i></p> <h2>AUTHOR</h2>
<p>Soeren Gebbert</p> <h2>SOURCE CODE</h2>
<p>Available at: r3.neighbors source code (history)</p>
<p>Latest change: Friday Feb 07 19:16:09 2025 in commit: a82a39f673b97fafcfce1604dc3e6015cb96487a</p>
<p>Main index | 3D raster index | Topics index | Keywords index | Graphical index | Full index</p>
<p>© 2003-2026 GRASS Development Team, GRASS 8.5.0 Reference Manual</p>
