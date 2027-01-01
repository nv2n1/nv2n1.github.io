---
title: "r.cost(1)"
name: "r-cost"
section: "1"
letter: "r"
url: "/docs/linux/man/1-r-cost/"
description: "r.cost – Creates a raster map showing the cumulative cost of moving between different geographic locations on an input raster map whose cell category values represent cost."
---

<p><i></i><b>r.cost</b> - Creates a raster map showing the cumulative cost of moving between different geographic locations on an input raster map whose cell category values represent cost.</p> <h2>KEYWORDS</h2>
<p>raster, cost surface, cumulative costs, cost allocation</p> <h2>SYNOPSIS</h2>
<p>r.cost r.cost --help r.cost [-knrib] input=name output=name [solver=name] [nearest=name] [outdir=name] [start_points=name] [stop_points=name] [start_raster=name] [start_coordinates=east,north[,east,north,...]] [stop_coordinates=east,north[,east,north,...]] [max_cost=value] [null_cost=value] [memory=memory in MB] [--overwrite] [--help] [--verbose] [--quiet] [--ui]</p><h3>Flags:</h3><dl> 
<dt><b>-k</b></dt> 
<dd>Use the ’Knight’s move’; slower, but more accurate</dd> 
<dt><b>-n</b></dt> 
<dd>Keep null values in output raster map</dd> 
<dt><b>-r</b></dt> 
<dd>Start with values in raster map</dd> 
<dt><b>-i</b></dt> 
<dd>Print info about disk space and memory requirements and exit</dd> 
<dt><b>-b</b></dt> 
<dd>Create bitmask encoded directions</dd> 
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
<dd>Name of input raster map containing grid cell cost information</dd> 
<dt><b>output</b>=<i>name</i> <b>[required]</b></dt> 
<dd>Name for output raster map</dd> 
<dt><b>solver</b>=<i>name</i></dt> 
<dd>Name of input raster map solving equal costs <br/> Helper variable to pick a direction if two directions have equal cumulative costs (smaller is better)</dd> 
<dt><b>nearest</b>=<i>name</i></dt> 
<dd>Name for output raster map with nearest start point</dd> 
<dt><b>outdir</b>=<i>name</i></dt> 
<dd>Name for output raster map to contain movement directions</dd> 
<dt><b>start_points</b>=<i>name</i></dt> 
<dd>Name of starting vector points map <br/> Or data source for direct OGR access</dd> 
<dt><b>stop_points</b>=<i>name</i></dt> 
<dd>Name of stopping vector points map <br/> Or data source for direct OGR access</dd> 
<dt><b>start_raster</b>=<i>name</i></dt> 
<dd>Name of starting raster points map</dd> 
<dt><b>start_coordinates</b>=<i>east,north[,</i><i>east,north</i>,...]</dt> 
<dd>Coordinates of starting point(s) (E,N)</dd> 
<dt><b>stop_coordinates</b>=<i>east,north[,</i><i>east,north</i>,...]</dt> 
<dd>Coordinates of stopping point(s) (E,N)</dd> 
<dt><b>max_cost</b>=<i>value</i></dt> 
<dd>Maximum cumulative cost <br/> Default: <i>0</i></dd> 
<dt><b>null_cost</b>=<i>value</i></dt> 
<dd>Cost assigned to null cells. By default, null cells are excluded</dd> 
<dt><b>memory</b>=<i>memory in MB</i></dt> 
<dd>Maximum memory to be used (in MB) <br/> Cache size for raster rows <br/> Default: <i>300</i></dd>
</dl><h2>DESCRIPTION</h2>
<p><i>r.cost</i> determines the cumulative cost of moving to each cell on a <i>cost surface</i> (the <b>input</b> raster map) from other user-specified cell(s) whose locations are specified by their geographic coordinate(s). Each cell in the original cost surface map will contain a category value which represents the cost of traversing that cell. <i>r.cost</i> will produce 1) an <b>output</b> raster map in which each cell contains the lowest total cost of traversing the space between each cell and the user-specified points (diagonal costs are multiplied by a factor that depends on the dimensions of the cell) and 2) a second raster map layer showing the movement direction to the next cell on the path back to the start point (see Movement Direction). This module uses the current geographic region settings. The <b>output</b> map will be of the same data format as the <b>input</b> map, integer or floating point.</p> <h2>OPTIONS</h2>
<p>The <b>input</b> <i>name</i> is the name of a raster map whose category values represent the surface cost. The <b>output</b> <i>name</i> is the name of the resultant raster map of cumulative cost. The <b>outdir</b> <i>name</i> is the name of the resultant raster map of movement directions (see Movement Direction).</p>
<p><i>r.cost</i> can be run with three different methods of identifying the starting point(s). One or more points (geographic coordinate pairs) can be provided as specified <b>start_coordinates</b> on the command line, from a vector points file, or from a raster map. All non-NULL cells are considered to be starting points.</p>
<p>Each <i>x,y</i> <b>start_coordinates</b> pair gives the geographic location of a point from which the transportation cost should be figured. As many points as desired can be entered by the user. These starting points can also be read from a vector points file through the <b>start_points</b> option or from a raster map through the <b>start_raster</b> option.</p>
<p><i>r.cost</i> will stop cumulating costs when either <b>max_cost</b> is reached, or one of the stop points given with <b>stop_coordinates</b> is reached. Alternatively, the stop points can be read from a vector points file with the <b>stop_points</b> option. During execution, once the cumulative cost to all stopping points has been determined, processing stops. <br/> Both sites read from a vector points file and those given on the command line will be processed.</p>
<p>The null cells in the <b>input</b> map can be assigned a (positive floating point) cost with the <b>null_cost</b> option. <br/> When input map null cells are given a cost with the <b>null_cost</b> option, the corresponding cells in the output map are no longer null cells. By using the <b>-n</b> flag, the null cells of the input map are retained as null cells in the output map.</p>
<p>As <i>r.cost</i> can run for a very long time, it can be useful to use the <b>--v</b> verbose flag to track progress.</p>
<p>The Knight’s move (<b>-k</b> flag) may be used to improve the accuracy of the output. In the diagram below, the center location (O) represents a grid cell from which cumulative distances are calculated. Those neighbors marked with an X are always considered for cumulative cost updates. With the <b>-k</b> option, the neighbors marked with a K are also considered. <br/>
</p>
<pre> . . . . . . . . . . . . . . .
 .   .   . K .   . K .   .   .
 . . . . . . . . . . . . . . .
 .   . K . X . X . X . K .   .
 . . . . . . . . . . . . . . .
 .   .   . X . O . X .   .   .
 . . . . . . . . . . . . . . .
 .   . K . X . X . X . K .   .
 . . . . . . . . . . . . . . .
 .   .   . K .   . K .   .   .
 . . . . . . . . . . . . . . .
</pre>
<p>Knight’s move example: <br/>
</p>
<table> <tr> <td><i>Flat cost surface without (left pane) and with the knight’s move (right pane). The default is to grow the cost outwards in 8 directions. Using the knight’s move grows it outwards in 16 directions.</i></td> </tr>
</table>
<p>If the <b>nearest</b> output parameter is specified, the module will calculate for each cell its nearest starting point based on the minimized accumulative cost while moving over the cost map.</p>
<p>The <b>solver</b> option helps to select a particular direction in case of multiple directions with equal costs. Sometimes fields with equal cumulative costs exist and multiple paths with equal costs would lead from a start point to a stop point. By default, a path along the edge of such a field would be produced or multiple paths of equal costs with the <b>-b</b> flag. An additional variable can be supplied with the <b>solver</b> option to help the algorithm pick a particular direction.</p>
<p>Example for solving multiple directions: <br/>
</p>
<table> <tr> <td><i>A field of equal cumulative costs with multiple paths (black). By default a path along the edge will be selected (red). Path selection can be controlled with the solver option (blue).</i></td> </tr>
</table>
<p>Multiple directions can be solved as in the above example with the following steps:</p>
<dl> 
<dt><b>1</b></dt> 
<dd>Create multiple directions with <b>r.cost</b>/<b>r.walk</b> using the <b>-b</b> flag</dd> 
<dt><b>2</b></dt> 
<dd>Extract paths using <b>r.path format=bitmask</b></dd> 
<dt><b>3</b></dt> 
<dd>Calculate the distance from NULL cells to paths using <b>r.grow.distance -n input=&lt;paths from r.path&gt;</b></dd> 
<dt><b>4</b></dt> 
<dd>Invert the sign of the distances with <b>r.mapcalc</b> because for the solver smaller is better, and here we want to get the center of an area with multiple directions</dd> 
<dt><b>5</b></dt> 
<dd>Use these negative distances as solver for a second pass of <b>r.cost</b></dd> 
<dt><b>6</b></dt> 
<dd>Extract paths again with <b>r.path</b> to get a geometrically optimized solution</dd>
</dl> <h2>NULL CELLS</h2>
<p>By default null cells in the input raster map are excluded from the algorithm, and thus retained in the output map.</p>
<p>If one wants <b>r.cost</b> to transparently cross any region of null cells, the <b>null_cost</b>=0.0 option should be used. Then null cells just propagate the adjacent costs. These cells can be retained as null cells in the output map by using the <b>-n</b> flag.</p> <h2>NOTES</h2>
<p>Paths from any point to the nearest starting point of <i>r.cost</i> can be extracted with <i>r.path</i> by using the direction output map of <i>r.cost</i>.</p> <h3>Algorithm notes</h3>
<p>The fundamental approach to calculating minimum travel cost is as follows:</p>
<p>The user generates a raster map indicating the cost of traversing each cell in the north-south and east-west directions. This map, along with a set of starting points are submitted to <i>r.cost</i>. The starting points are put into a heap of cells from which costs to the adjacent cells are to be calculated. The cell on the heap with the lowest cumulative cost is selected for computing costs to the neighboring cells. Costs are computed and those cells are put on the heap and the originating cell is finalized. This process of selecting the lowest cumulative cost cell, computing costs to the neighbors, putting the neighbors on the heap and removing the originating cell from the heap continues until the heap is empty.</p>
<p>The most time consuming aspect of this algorithm is the management of the heap of cells for which cumulative costs have been at least initially computed. <i>r.cost</i> uses a minimum heap for efficiently tracking the next cell with the lowest cumulative costs.</p>
<p><i>r.cost</i>, like most all GRASS raster programs, is also made to be run on maps larger that can fit in available computer memory. As the algorithm works through the dynamic heap of cells it can move almost randomly around the entire area. <i>r.cost</i> divides the entire area into a number of pieces and swaps these pieces in and out of memory (to and from disk) as needed. This provides a virtual memory approach optimally designed for 2-D raster maps. The amount of memory to be used by <i>r.cost</i> can be controlled with the <b>memory</b> option, default is 300 MB. For systems with less memory this value will have to be set to a lower value.</p> <h2>EXAMPLES</h2>
<p>Consider the following example: <br/>
</p>
<pre>       Input:
         COST SURFACE
       . . . . . . . . . . . . . . .
       . 2 . 2 . 1 . 1 . 5 . 5 . 5 .
       . . . . . . . . . . . . . . .
       . 2 . 2 . 8 . 8 . 5 . 2 . 1 .
       . . . . . . . . . . . . . . .
       . 7 . 1 . 1 . 8 . 2 . 2 . 2 .
       . . . . . . . . . . . . . . .
       . 8 . 7 . 8 . 8 . 8 . 8 . 5 .
       . . . . . . . . . . _____ . .
       . 8 . 8 . 1 . 1 . 5 | <b>3</b> | 9 .
       . . . . . . . . . . |___| . .
       . 8 . 1 . 1 . 2 . 5 . 3 . 9 .
       . . . . . . . . . . . . . . .
Output (using -k):                Output (not using -k):
   CUMULATIVE COST SURFACE           CUMULATIVE COST SURFACE
 . . . . . . . . . . . . . . .     . . . . <b>* * * * *</b> . . . . . .
 . 21. 21. 20. 19. 17. 15. 14.     . 22. 21<b>* 21* 20*</b> 17. 15. 14.
 . . . . . . . . . . . . . . .     . . . . <b>* * * * *</b> . . . . . .
 . 20. 19. 22. 19. 15. 12. 11.     . 20. 19. 22<b>* 20*</b> 15. 12. 11.
 . . . . . . . . . . . . . . .     . . . . . . <b>* * * * *</b> . . . .
 . 22. 18. 17. 17. 12. 11.  9.     . 22. 18. 17<b>* 18* 13*</b> 11.  9.
 . . . . . . . . . . . . . . .     . . . . . . <b>* * * * *</b> . . . .
 . 21. 14. 13. 12.  8.  6.  6.     . 21. 14. 13. 12.  8.  6.  6.
 . . . . . . . . . .  _____. .     . . . . . . . . . . . . . . .
 . 16. 13.  8.  7.  4 | <b>0</b> | 6.     . 16. 13.  8. 7 .  4.  0.  6.
 . . . . . . . . . .  |___|. .     . . . . . . . . . . . . . . .
 . 14.  9.  8.  9.  6.  3.  8.     . 14.  9.  8. 9 .  6.  3.  8.
 . . . . . . . . . . . . . . .     . . . . . . . . . . . . . . .
</pre>
<p>The user-provided starting location in the above example is the boxed <b>3</b> in the above input map. The costs in the output map represent the total cost of moving from each box (&quot;cell&quot;) to one or more (here, only one) starting location(s). Cells surrounded by asterisks are those that are different between operations using and not using the Knight’s move (<b>-k</b>) option.</p> <h3>Output analysis</h3>
<p>The output map can be viewed, for example, as an elevation model in which the starting location(s) is/are the lowest point(s). Outputs from <i>r.cost</i> can be used as inputs to <i>r.path</i> , in order to trace the least-cost path given by this model between any given cell and the <i>r.cost</i> starting location(s). The two programs, when used together, generate least-cost paths or corridors between any two map locations (cells).</p> <h3>Shortest distance surfaces</h3>
<p>The <i>r.cost</i> module allows for computing the shortest distance of each pixel from raster lines, such as determining the shortest distances of households to the nearby road. For this cost surfaces with cost value 1 are used. The calculation is done with <i>r.cost</i> as follows (example for Spearfish region): <br/>
</p>
<pre>  g.region raster=roads -p
  r.mapcalc &quot;area.one = 1&quot;
  r.cost -k input=area.one output=distance start_raster=roads
  d.rast distance
  d.rast.num distance
  #transform to metric distance from cell distance using the raster resolution:
  r.mapcalc &quot;dist_meters = distance * (ewres()+nsres())/2.&quot;
  d.rast dist_meters
</pre> <h2>Movement Direction</h2>
<p>The movement direction surface is created to record the sequence of movements that created the cost accumulation surface. This movement direction surface can be used by <i>r.path</i> to recover a path from an end point back to the start point. The direction of each cell points towards the next cell. The directions are recorded as degrees CCW from East: <br/>
</p>
<pre>       112.5      67.5         i.e. a cell with the value 135
157.5  135   90   45   22.5    means the next cell is to the north-west
       180   x   360
202.5  225  270  315  337.5
       247.5     292.5
</pre> <h3>Cost allocation</h3>
<p>Example: calculation of the cost allocation map &quot;costalloc&quot; and the cumulative cost map &quot;costsurf&quot; for given starting points (map &quot;sources&quot;) and given cost raster map &quot;costs&quot;: <br/>
</p>
<pre>r.cost input=costs start_raster=sources output=costsurf nearest=costalloc
</pre> <h3>Find the minimum cost path</h3>
<p>Once <i>r.cost</i> computes the cumulative cost map and an associated movement direction map, <i>r.path</i> can be used to find the minimum cost path.</p> <h2>SEE ALSO</h2>
<p><i></i> <i>r.walk,</i> <i>r.path,</i> <i>r.in.ascii,</i> <i>r.mapcalc,</i> <i>r.out.ascii</i> <i></i></p> <h2>AUTHORS</h2>
<p>Antony Awaida, Intelligent Engineering Systems Laboratory, M.I.T. <br/> James Westervelt, U.S.Army Construction Engineering Research Laboratory <br/> Updated for Grass 5 by Pierre de Mouveaux (pmx@audiovu.com) <br/> Markus Metz <br/> Multiple path directions sponsored by mundialis</p> <h2>SOURCE CODE</h2>
<p>Available at: r.cost source code (history)</p>
<p>Latest change: Monday Feb 09 18:47:00 2026 in commit: 8cec756bc3c21c1086ba7c09dfda94b6a0e82f04</p>
<p>Main index | Raster index | Topics index | Keywords index | Graphical index | Full index</p>
<p>© 2003-2026 GRASS Development Team, GRASS 8.5.0 Reference Manual</p>
