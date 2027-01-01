---
title: "v.mkgrid(1)"
name: "v-mkgrid"
section: "1"
letter: "v"
url: "/docs/linux/man/1-v-mkgrid/"
description: "v.mkgrid – Creates a vector map of a user-defined grid."
---

<p><i></i><b>v.mkgrid</b> - Creates a vector map of a user-defined grid.</p> <h2>KEYWORDS</h2>
<p>vector, geometry, grid, point pattern, hexagon</p> <h2>SYNOPSIS</h2>
<p>v.mkgrid v.mkgrid --help v.mkgrid [-had] map=name [grid=rows,columns] [position=string] [coordinates=east,north] [box=width,height] [angle=float] [breaks=integer] [type=string] [--overwrite] [--help] [--verbose] [--quiet] [--ui]</p><h3>Flags:</h3><dl> 
<dt><b>-h</b></dt> 
<dd>Create hexagons (default: rectangles)</dd> 
<dt><b>-a</b></dt> 
<dd>Allow asymmetric hexagons</dd> 
<dt><b>-d</b></dt> 
<dd>EXPERIMENTAL: Add diagonals to rectangular lines <br/> Applies only to lines for rectangles</dd> 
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
<dt><b>map</b>=<i>name</i> <b>[required]</b></dt> 
<dd>Name for output vector map</dd> 
<dt><b>grid</b>=<i>rows,columns</i></dt> 
<dd>Number of rows and columns in grid</dd> 
<dt><b>position</b>=<i>string</i></dt> 
<dd>Where to place the grid <br/> Options: <i>region, coor</i> <br/> Default: <i>region</i> <br/> <b>region</b>: current region <br/> <b>coor</b>: use ’coor’ and ’box’ options</dd> 
<dt><b>coordinates</b>=<i>east,north</i></dt> 
<dd>Lower left easting and northing coordinates of map</dd> 
<dt><b>box</b>=<i>width,height</i></dt> 
<dd>Width and height of boxes in grid</dd> 
<dt><b>angle</b>=<i>float</i></dt> 
<dd>Angle of rotation (in degrees counter-clockwise) <br/> Default: <i>0</i></dd> 
<dt><b>breaks</b>=<i>integer</i></dt> 
<dd>Number of vertex points per grid cell <br/> Options: <i>0-60</i> <br/> Default: <i>0</i></dd> 
<dt><b>type</b>=<i>string</i></dt> 
<dd>Output feature type <br/> Options: <i>point, line, area</i> <br/> Default: <i>area</i></dd>
</dl><h2>DESCRIPTION</h2>
<p><i>v.mkgrid</i> creates a vector map representation of a regular coordinate grid. Point, line, and area vector grids can be created.</p> <h2>NOTES</h2>
<p>Grid points created with the <b>type=point</b> option will be placed at the <i>center</i> of each grid cell, like centroids with the default <b>type=area</b> option.</p>
<p>Grid lines created with the <b>type=line</b> option will be identical to the edges of each grid cell, like boundaries with the default <b>type=area</b> option.</p>
<p>The resultant grid can be rotated around the origin (center of the grid) with the <b>angle</b> option.</p>
<p>Optionally hexagons can be created with the <b>-h</b> flag. Hexagons are by default symmetric. Asymmetric hexagons can be allowed with the <b>-a</b> flag.</p>
<p>This module is NOT to be used to generate a vector map of USGS quadrangles, because USGS quads are not exact rectangles.</p> <h2>EXAMPLES</h2> <h3>Creating a global grid in a latitude-longitude</h3>
<p>To be run in a latitude-longitude project (WGS84) <br/>
</p>
<pre># set the region:
g.region n=90 s=-90 w=-180 e=180 res=10 -p
projection: 3 (Latitude-Longitude)
zone:       0
datum:      wgs84
ellipsoid:  wgs84
north:      90N
south:      90S
west:       180W
east:       180E
nsres:      10
ewres:      10
rows:       18
cols:       36
cells:      648
# create 10 degree size grid:
v.mkgrid map=grid_10deg
# create 20 degree size grid:
v.mkgrid map=grid_20deg box=20,20
</pre> <h3>Creating a grid in a metric projection</h3>
<p>Creating a 4x3 grid, cells 20km a side, with lower left corner at 2716500,6447000: <br/>
</p>
<pre>v.mkgrid map=coro_grid grid=4,3 position=coor coordinates=2716500,6447000 box=20000,20000
</pre> <h3>Creating a positioned grid in a latitude-longitude</h3>
<p>Creating a 10x12 lat/lon grid, cells 2 arc-min a side, with lower left corner at 167deg 52min east, 47deg 6min south. For use with e.g. QGIS you can then pull this grid into a project with projected coordinate reference system (CRS) using <i>v.proj</i> before exporting as a vector file with <i>v.out.ogr</i> (within GRASS you could just use <i>d.grid -w</i> from the project with projected CRS for the same effect): <br/>
</p>
<pre>v.mkgrid map=p2min_grid grid=10,12 position=coor coordinates=167:52E,47:06S box=0:02,0:02
</pre> <h3>Creating a simple point pattern</h3>
<p>North Carolina sample dataset example, creating a 1km spaced point grid based on the current region extent defined by the &quot;elevation&quot; map: <br/>
</p>
<pre>g.region raster=elevation res=1000 -pa
v.mkgrid type=point map=pointpattern
</pre> <h3>Creating a regular point pattern</h3>
<p>North Carolina sample dataset example, creating a regular spaced point grid based on the current region extent defined by the &quot;elevation&quot; map, using a two-step approach: <br/>
</p>
<pre># create first set of points, covering extent of &quot;elevation&quot; raster map
g.region raster=elevation res=1000 -pa
v.mkgrid type=point map=pointpattern1
# shift grid by half point distance (map units)
g.region n=n+500 w=w+500 e=e+500 s=s+500 -p
# create second set of points
v.mkgrid type=point map=pointpattern2
# merge into final point pattern
v.patch input=pointpattern1,pointpattern2 output=pointpattern3
</pre><p>Different point patterns for sampling design</p> <h3>Creating hexagons in a metric projection</h3>
<p>North Carolina sample dataset example, creating regular hexagons based on the current region extent defined by the &quot;elevation&quot; map and raster resolution for the hexagon size: <br/>
</p>
<pre>g.region raster=elevation res=5000 -pa
v.mkgrid map=hexagons -h
d.grid 5000
</pre><p>Hexagon map</p> <h3>Using hexagons for point density</h3>
<p>To compute point density in a hexagonal grid for the vector map <i>points_of_interest</i> in the basic North Carolina sample dataset, the vector map itself is used to set extent of the computational region. The resolution is based on the desired size of hexagons. <br/>
</p>
<pre>g.region vector=points_of_interest res=2000 -pa
</pre>
<p>The hexagonal grid is created as a vector map based on the previously selected extent and size of the grid. <br/>
</p>
<pre>v.mkgrid map=hexagons -h
</pre>
<p>The following counts the number of points per hexagon using the <i>v.vect.stats</i> module. <br/>
</p>
<pre>v.vect.stats points=points_of_interest areas=hexagons count_column=count
</pre>
<p>Users should note that some of the points may be outside the grid since the hexagons cannot cover all the area around the edges (the computational region extent needs to be enlarged if all points should be considered). The last command sets the vector map color table to viridis based on the count column. <br/>
</p>
<pre>v.colors map=hexagons use=attr column=count color=viridis
</pre><p>Point density in a hexagonal grid</p> <h2>SEE ALSO</h2>
<p><i></i> <i>d.grid,</i> <i>v.in.region,</i> <i>v.patch,</i> <i>v.vect.stats</i> <i></i></p> <h2>AUTHORS</h2>
<p>Michael Higgins, U.S.Army Construction Engineering Research Laboratory</p>
<p>Update for new vectors Radim Blazek 10/2004</p> <h2>SOURCE CODE</h2>
<p>Available at: v.mkgrid source code (history)</p>
<p>Latest change: Friday Aug 08 09:39:19 2025 in commit: ed72c71d8580e872cd6fd345c84a15c324764465</p>
<p>Main index | Vector index | Topics index | Keywords index | Graphical index | Full index</p>
<p>© 2003-2026 GRASS Development Team, GRASS 8.5.0 Reference Manual</p>
