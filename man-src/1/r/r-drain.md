---
title: "r.drain(1)"
name: "r-drain"
section: "1"
letter: "r"
url: "/docs/linux/man/1-r-drain/"
description: "r.drain – Traces a flow through an elevation model or cost surface on a raster map."
---

<p><i></i><b>r.drain</b> - Traces a flow through an elevation model or cost surface on a raster map.</p> <h2>KEYWORDS</h2>
<p>raster, hydrology, cost surface</p> <h2>SYNOPSIS</h2>
<p>r.drain r.drain --help r.drain [-cand] input=name [direction=name] output=name [drain=name] [start_coordinates=east,north[,east,north,...]] [start_points=name[,name,...]] [--overwrite] [--help] [--verbose] [--quiet] [--ui]</p><h3>Flags:</h3><dl> 
<dt><b>-c</b></dt> 
<dd>Copy input cell values on output</dd> 
<dt><b>-a</b></dt> 
<dd>Accumulate input values along the path</dd> 
<dt><b>-n</b></dt> 
<dd>Count cell numbers along the path</dd> 
<dt><b>-d</b></dt> 
<dd>The input raster map is a cost surface (direction surface must also be specified)</dd> 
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
<dd>Name of input elevation or cost surface raster map</dd> 
<dt><b>direction</b>=<i>name</i></dt> 
<dd>Name of input movement direction map associated with the cost surface <br/> Direction in degrees CCW from east</dd> 
<dt><b>output</b>=<i>name</i> <b>[required]</b></dt> 
<dd>Name for output raster map</dd> 
<dt><b>drain</b>=<i>name</i></dt> 
<dd>Name for output drain vector map <br/> Recommended for cost surface made using knight’s move</dd> 
<dt><b>start_coordinates</b>=<i>east,north[,</i><i>east,north</i>,...]</dt> 
<dd>Coordinates of starting point(s) (E,N)</dd> 
<dt><b>start_points</b>=<i>name[,</i><i>name</i>,...]</dt> 
<dd>Name of starting vector points map(s)</dd>
</dl><h2>DESCRIPTION</h2>
<p><i>r.drain</i> traces a flow through a least-cost path in an elevation model or cost surface. For cost surfaces, a movement direction map must be specified with the <b>direction</b> option and the <b>-d</b> flag to trace a flow path following the given directions. Such a movement direction map can be generated with <i>r.walk</i>, <i>r.cost</i>, <i>r.slope.aspect</i> or <i>r.watershed</i> provided that the direction is in degrees, measured counterclockwise from east.</p>
<p>The <b>output</b> raster map will show one or more least-cost paths between each user-provided location(s) and the minima (low category values) in the raster <b>input</b> map. If the <b>-d</b> flag is used the output least-cost paths will be found using the direction raster map. By default, the <b>output</b> will be an integer CELL map with category 1 along the least cost path, and null cells elsewhere.</p>
<p>With the <b>-c</b> (<i>copy</i>) flag, the input raster map cell values are copied verbatim along the path. With the <b>-a</b> (<i>accumulate</i>) flag, the accumulated cell value from the starting point up to the current cell is written on output. With either the <b>-c</b> or the <b>-a</b> flags, the <b>output</b> map is created with the same cell type as the <b>input</b> raster map (integer, float or double). With the <b>-n</b> (<i>number</i>) flag, the cells are numbered consecutively from the starting point to the final point. The <b>-c</b>, <b>-a</b>, and <b>-n</b> flags are mutually incompatible.</p>
<p>For an elevation surface, the path is calculated by choosing the steeper &quot;slope&quot; between adjacent cells. The slope calculation accurately accounts for the variable scale in lat-lon projections. For a cost surface, the path is calculated by following the movement direction surface back to the start point given in <i>r.walk</i> or <i>r.cost</i>. The path search stops as soon as a region border or a neighboring NULL cell is encountered, because in these cases the direction can not be determined (the path could continue outside the current region).</p>
<p>The <b>start_coordinates</b> parameter consists of map E and N grid coordinates of a starting point. Each x,y pair is the easting and northing (respectively) of a starting point from which a least-cost corridor will be developed. The <b>start_points</b> parameter can take multiple vector maps containing additional starting points. Up to 1024 starting points can be input from a combination of the <b>start_coordinates</b> and <b>start_points</b> parameters.</p> <h3>Explanation of output values</h3>
<p>Consider the following example: <br/>
</p>
<pre>Input:                          Output:
  ELEVATION SURFACE               LEAST COST PATH
. . . . . . . . . . . . . . .    . . . . . . . . . . . . . . .
. 19. 20. 18. 19. 16. 15. 15.    .   .   .   .   .   .   .   .
. .  ---  . . . . . . . . . .    . . . . . . . . . . . . . . .
. 20| 19| 17. 16. 17. 16. 16.    .   . 1 . 1 . 1 .   .   .   .
. .  ---  . . . . . . . . . .    . . . . . . . . . . . . . . .
. 18. 18. 24. 18. 15. 12. 11.    .   .   .   .   . 1 .   .   .
. . . . . . . . . . . . . . .    . . . . . . . . . . . . . . .
. 22. 16. 16. 18. 10. 10. 10.    .   .   .   .   . 1 .   .   .
. . . . . . . . . . . . . . .    . . . . . . . . . . . . . . .
. 17. 15. 15. 15. 10. 8 . 8 .    .   .   .   .   .   . 1 .   .
. . . . . . . . . . . . . . .    . . . . . . . . . . . . . . .
. 24. 16. 8 . 7 . 8 . 0 . 12.    .   .   .   .   .   . 1 .   .
. . . . . . . . . . . . . . .    . . . . . . . . . . . . . . .
. 17. 9 . 8 . 7 . 8 . 6 . 12.    .   .   .   .   .   .   .   .
. . . . . . . . . . . . . . .    . . . . . . . . . . . . . . .
</pre>
<p>The user-provided starting location in the above example is the boxed <b>19</b> in the left-hand map. The path in the output shows the least-cost corridor for moving from the starting box to the lowest (smallest) possible point. This is the path a raindrop would take in this landscape.</p>
<p>With the <b>-c</b> <i>(copy)</i> flag, you get the following result: <br/>
</p>
<pre>Input:                          Output:
  ELEVATION SURFACE               LEAST COST PATH
. . . . . . . . . . . . . . .    . . . . . . . . . . . . . . .
. 19. 20. 18. 19. 16. 15. 15.    .   .   .   .   .   .   .   .
. .  ---  . . . . . . . . . .    . . . . . . . . . . . . . . .
. 20| 19| 17. 16. 17. 16. 16.    .   . 19. 17. 16.   .   .   .
. .  ---  . . . . . . . . . .    . . . . . . . . . . . . . . .
. 18. 18. 24. 18. 15. 12. 11.    .   .   .   .   . 15.   .   .
. . . . . . . . . . . . . . .    . . . . . . . . . . . . . . .
. 22. 16. 16. 18. 10. 10. 10.    .   .   .   .   . 10.   .   .
. . . . . . . . . . . . . . .    . . . . . . . . . . . . . . .
. 17. 15. 15. 15. 10. 8 . 8 .    .   .   .   .   .   . 8 .   .
. . . . . . . . . . . . . . .    . . . . . . . . . . . . . . .
. 24. 16. 8 . 7 . 8 . 0 .12 .    .   .   .   .   .   . 0 .   .
. . . . . . . . . . . . . . .    . . . . . . . . . . . . . . .
. 17. 9 . 8 . 7 . 8 . 6 .12 .    .   .   .   .   .   .   .   .
. . . . . . . . . . . . . . .    . . . . . . . . . . . . . . .
Note that the last <i>0</i> will not be put in the null values map.
</pre>
<p>With the <b>-a</b> <i>(accumulate)</i> flag, you get the following result: <br/>
</p>
<pre>Input:                          Output:
  ELEVATION SURFACE               LEAST COST PATH
. . . . . . . . . . . . . . .    . . . . . . . . . . . . . . .
. 19. 20. 18. 19. 16. 15. 15.    .   .   .   .   .   .   .   .
. .  ---  . . . . . . . . . .    . . . . . . . . . . . . . . .
. 20| 19| 17. 16. 17. 16. 16.    .   . 19. 36. 52.   .   .   .
. .  ---  . . . . . . . . . .    . . . . . . . . . . . . . . .
. 18. 18. 24. 18. 15. 12. 11.    .   .   .   .   . 67.   .   .
. . . . . . . . . . . . . . .    . . . . . . . . . . . . . . .
. 22. 16. 16. 18. 10. 10. 10.    .   .   .   .   . 77.   .   .
. . . . . . . . . . . . . . .    . . . . . . . . . . . . . . .
. 17. 15. 15. 15. 10. 8 . 8 .    .   .   .   .   .   . 85.   .
. . . . . . . . . . . . . . .    . . . . . . . . . . . . . . .
. 24. 16. 8 . 7 . 8 . 0 .12 .    .   .   .   .   .   . 85.   .
. . . . . . . . . . . . . . .    . . . . . . . . . . . . . . .
. 17. 9 . 8 . 7 . 8 . 6 .12 .    .   .   .   .   .   .   .   .
. . . . . . . . . . . . . . .    . . . . . . . . . . . . . . .
</pre>
<p>With the <b>-n</b> <i>(number)</i> flag, you get the following result: <br/>
</p>
<pre>Input:                          Output:
  ELEVATION SURFACE               LEAST COST PATH
. . . . . . . . . . . . . . .    . . . . . . . . . . . . . . .
. 19. 20. 18. 19. 16. 15. 15.    .   .   .   .   .   .   .   .
. .  ---  . . . . . . . . . .    . . . . . . . . . . . . . . .
. 20| 19| 17. 16. 17. 16. 16.    .   . 1 . 2 . 3 .   .   .   .
. .  ---  . . . . . . . . . .    . . . . . . . . . . . . . . .
. 18. 18. 24. 18. 15. 12. 11.    .   .   .   .   . 4 .   .   .
. . . . . . . . . . . . . . .    . . . . . . . . . . . . . . .
. 22. 16. 16. 18. 10. 10. 10.    .   .   .   .   . 5 .   .   .
. . . . . . . . . . . . . . .    . . . . . . . . . . . . . . .
. 17. 15. 15. 15. 10. 8 . 8 .    .   .   .   .   .   . 6 .   .
. . . . . . . . . . . . . . .    . . . . . . . . . . . . . . .
. 24. 16. 8 . 7 . 8 . 0 .12 .    .   .   .   .   .   . 7 .   .
. . . . . . . . . . . . . . .    . . . . . . . . . . . . . . .
. 17. 9 . 8 . 7 . 8 . 6 .12 .    .   .   .   .   .   .   .   .
. . . . . . . . . . . . . . .    . . . . . . . . . . . . . . .
</pre><p>With the <b>-d</b> <i>(direction)</i> flag, the direction raster is used for the input, rather than the elevation surface. The output is then created according to one of the <b>-can</b> flags.
</p><pre>The directions are recorded as degrees CCW from East:
       112.5     67.5         i.e. a cell with the value 135
157.5  135   90  45   22.5    means the next cell is to the North-West
       180   x   0
202.5  225  270  315  337.5
       247.5     292.5
</pre> <h2>NOTES</h2>
<p>If no direction input map is given, <i>r.drain</i> currently finds only the lowest point (the cell having the smallest category value) in the input file that can be reached through directly adjacent cells that are less than or equal in value to the cell reached immediately prior to it; therefore, it will not necessarily reach the lowest point in the input file. It currently finds <i>pits</i> in the data, rather than the lowest point in the entire input map. The <i>r.fill.dir</i>, <i>r.terraflow</i>, and <i>r.basins.fill</i> modules can be used to fill in subbasins prior to processing with <i>r.drain</i>.</p>
<p><i>r.drain</i> will not give sane results at the region boundary. On outer rows and columns bordering the edge of the region, the flow direction is always directly out of the map. In this case, the user could try adjusting the region extents slightly with <i>g.region</i> to allow additional outlet paths for <i>r.drain</i>.</p> <h2>EXAMPLES</h2> <h3>Path to the lowest point</h3>
<p>In this example we compute drainage paths from two given points following decreasing elevation values to the lowest point. We are using the full North Carolina sample dataset. First we create the two points from a text file using <i>v.in.ascii</i> module (here the text file is CSV and we are using unix here-file syntax with EOF, in GUI just enter the values directly for the parameter input): <br/>
</p>
<pre>v.in.ascii input=- output=start format=point separator=comma &lt;&lt;EOF
638667.15686275,220610.29411765
638610.78431373,220223.03921569
EOF
</pre>
<p>Now we compute the drainage path: <br/>
</p>
<pre>r.drain input=elev_lid792_1m output=drain_path drain=drain start_points=start
</pre>
<p>Before we visualize the result, we set a color table for the elevation we are using and we create a shaded relief map: <br/>
</p>
<pre>r.colors map=elev_lid792_1m color=elevation
r.relief input=elev_lid792_1m output=relief
</pre>
<p>Finally we visualize all the input and output data: <br/>
</p>
<pre>d.shade shade=relief color=elev_lid792_1m
d.vect map=drain_path color=0:0:61 width=4 legend_label=&quot;drainage paths&quot;
d.vect map=start color=none fill_color=224:0:0 icon=basic/circle size=15 legend_label=origins
d.legend.vect -b
</pre><p><i>Figure: Drainage paths from two points flowing into the points with</i> <i>lowest values</i></p> <h3>Path following directions</h3>
<p>To continue flow even after it hits a depression, we need to supply a direction raster map which will tell the <i>r.drain</i> module how to continue from the depression. To get these directions, we use the <i>r.watershed</i> module: <br/>
</p>
<pre>r.watershed elevation=elev_lid792_1m accumulation=accum drainage=drain_dir
</pre>
<p>The directions are categorical and we convert them to degrees using raster algebra: <br/>
</p>
<pre>r.mapcalc &quot;drain_deg = if(drain_dir != 0, 45. * abs(drain_dir), null())&quot;
</pre>
<p>Together with directions, we need to provide the <i>r.drain</i> module with cost values. We don’t have any cost to assign to specific cells, so we create a constant surface: <br/>
</p>
<pre>r.mapcalc &quot;const1 = 1&quot;
</pre>
<p>Now we are ready to compute the drainage paths. We are using the two points from the previous example. <br/>
</p>
<pre>r.drain -d input=const1 direction=drain_deg output=drain_path_2 drain=drain_2 start_points=start
</pre>
<p>We visualize the result in the same way as in the previous example. <br/> <i>Figure: Drainage paths from two points where directions from</i> <i>r.watershed were used</i></p> <h2>KNOWN ISSUES</h2>
<p>Sometimes, when the differences among integer cell category values in the <i>r.cost</i> cumulative cost surface output are small, this cumulative cost output cannot accurately be used as input to <i>r.drain</i> (<i>r.drain</i> will output bad results). This problem can be circumvented by making the differences between cell category values in the cumulative cost output bigger. It is recommended that if the output from <i>r.cost</i> is to be used as input to <i>r.drain</i>, the user multiply the <i>r.cost</i> input cost surface map by the value of the map’s cell resolution, before running <i>r.cost</i>. This can be done using <i>r.mapcalc</i>. The map resolution can be found using <i>g.region</i>. This problem doesn’t arise with floating point maps.</p> <h2>SEE ALSO</h2>
<p><i></i> <i>g.region,</i> <i>r.cost,</i> <i>r.fill.dir,</i> <i>r.basins.fill,</i> <i>r.watershed,</i> <i>r.terraflow,</i> <i>r.mapcalc,</i> <i>r.walk</i> <i></i></p> <h2>AUTHORS</h2>
<p>Completely rewritten by Roger S. Miller, 2001 <br/> July 2004 at WebValley 2004, error checking and vector points added by Matteo Franchi (Liceo Leonardo Da Vinci, Trento) and Roberto Flor (ITC-irst, Trento, Italy)</p> <h2>SOURCE CODE</h2>
<p>Available at: r.drain source code (history)</p>
<p>Latest change: Saturday Oct 25 22:50:58 2025 in commit: ee87f21833475fd40805f58d1702f7d64478a27b</p>
<p>Main index | Raster index | Topics index | Keywords index | Graphical index | Full index</p>
<p>© 2003-2026 GRASS Development Team, GRASS 8.5.0 Reference Manual</p>
