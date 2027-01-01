---
title: "r.viewshed(1)"
name: "r-viewshed"
section: "1"
letter: "r"
url: "/docs/linux/man/1-r-viewshed/"
description: "r.viewshed – Computes the viewshed of a point on an elevation raster map. Default format: NULL (invisible), vertical angle wrt viewpoint (visible)."
---

<p><i></i><b>r.viewshed</b> - Computes the viewshed of a point on an elevation raster map. <br/> Default format: NULL (invisible), vertical angle wrt viewpoint (visible).</p> <h2>KEYWORDS</h2>
<p>raster, viewshed, line of sight, LOS</p> <h2>SYNOPSIS</h2>
<p>r.viewshed r.viewshed --help r.viewshed [-crbe] input=name output=name coordinates=east,north [observer_elevation=value] [target_elevation=value] [max_distance=value] [direction_range=min,max] [refraction_coeff=float] [memory=value] [directory=string] [--overwrite] [--help] [--verbose] [--quiet] [--ui]</p><h3>Flags:</h3><dl> 
<dt><b>-c</b></dt> 
<dd>Consider the curvature of the earth (current ellipsoid)</dd> 
<dt><b>-r</b></dt> 
<dd>Consider the effect of atmospheric refraction</dd> 
<dt><b>-b</b></dt> 
<dd>Output format is invisible = 0, visible = 1</dd> 
<dt><b>-e</b></dt> 
<dd>Output format is invisible = NULL, else current elev - viewpoint_elev</dd> 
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
<dd>Name of input elevation raster map</dd> 
<dt><b>output</b>=<i>name</i> <b>[required]</b></dt> 
<dd>Name for output raster map</dd> 
<dt><b>coordinates</b>=<i>east,north</i> <b>[required]</b></dt> 
<dd>Coordinates of viewing position</dd> 
<dt><b>observer_elevation</b>=<i>value</i></dt> 
<dd>Viewing elevation above the ground <br/> Default: <i>1.75</i></dd> 
<dt><b>target_elevation</b>=<i>value</i></dt> 
<dd>Offset for target elevation above the ground <br/> Default: <i>0.0</i></dd> 
<dt><b>max_distance</b>=<i>value</i></dt> 
<dd>Maximum visibility radius. By default infinity (-1) <br/> Default: <i>-1</i></dd> 
<dt><b>direction_range</b>=<i>min,max</i></dt> 
<dd>Minimum and maximum horizontal angle limiting viewshed (0 is East, counterclockwise) <br/> Options: <i>0-360</i></dd> 
<dt><b>refraction_coeff</b>=<i>float</i></dt> 
<dd>Refraction coefficient <br/> Options: <i>0.0-1.0</i> <br/> Default: <i>0.14286</i></dd> 
<dt><b>memory</b>=<i>value</i></dt> 
<dd>Amount of memory to use in MB <br/> Default: <i>500</i></dd> 
<dt><b>directory</b>=<i>string</i></dt> 
<dd>Directory to hold temporary files (they can be large)</dd>
</dl><h2>DESCRIPTION</h2>
<p><i>r.viewshed</i> is a module that computes the viewshed of a point on a raster terrain. That is, given an elevation raster, and the location of an observer, it generates a raster output map showing which cells are visible from the given location. The algorithm underlying <i>r.viewshed</i> minimizes both the CPU operations and the transfer of data between main memory and disk; as a result <i>r.viewshed</i> runs fast on very large rasters.</p> <h2>NOTES</h2>
<p>To run <i>r.viewshed</i>, the user must specify an input elevation map name, an output raster map name, and the location of the viewpoint.</p>
<p>For the time being the viewpoint (<b>coordinates</b> parameter) is assumed to be located inside the terrain. The viewpoint location is given in map coordinates.</p>
<p>The output raster map may have one of three possible formats, based on which flags are set.</p>
<p>By default, if no flag is set, the output is in angle-mode, and each point in the output map is marked as NULL if the point is not visible or the respective point in the elevation map is NULL. Otherwise, a value in [0, 180] representing the vertical angle with regard to the viewpoint, in degrees, if the point is visible. A value of 0 is directly below the specified viewing position, 90 is due horizontal. The angle to the cell containing the viewing position is undefined and set to 180.</p>
<p>If the <b>-b</b> flag is set, the output is in boolean-mode, and each point in the output map is marked as:</p> <ul> <li>0 if the point is no-data/null or not visible</li> <li>1 if the point is visible.</li>
</ul> <p>If the <b>-e</b> flag is set, the output is in elevation-mode, and each point in the output map is marked as:</p> <ul> <li>no-data (null), if the respective point in the elevation map is no-data (null)</li> <li>-1, if the point is not visible</li> <li>the difference in elevation between the point and the viewpoint, if the point is visible.</li>
</ul> <p>If you wish to identify the area of the map which is within the search radius but not visible, a combination of <i>r.buffer</i> and <i>r.mapcalc</i> can be used to create a negative of the viewshed map.</p>
<p>By default the elevations are not adjusted for the curvature of the earth. The user can turn this on with flag <b>-c</b>.</p>
<p>By default the observer is assumed to have height 1.75 map units above the terrain. The user can change this using option <b>observer_elevation</b>. The value entered is in the same units as the elevation.</p>
<p>By default the target is assumed to have height of 0 map units above the terrain. The user can change this using option <b>target_elevation</b> to determine if objects of a given height would be visible. The value entered is in the same units as the elevation.</p>
<p>By default there is no restriction on the maximum distance to which the observer can see. The user can set a maximum distance of visibility using option <b>max_distance</b>. The value entered is in the same units as the cell size of the raster.</p>
<p>The user can limit view horizontally by specifying a minimum and maximum directions using option <b>direction_range</b>. The angles are in degrees, CCW, East is 0. The angles should be between 0 and 360, e.g. direction_range=0,180 (north view), or direction_range=270,90 (east view).</p>
<p>Main memory usage: By default <i>r.viewshed</i> assumes it has 500MB of main memory, and sets up its internal data structures so that it does not require more than this amount of RAM. The user can set the amount of memory used by the program by setting the <b>memory</b> to the number of MB of memory they would like to be used.</p> <h3>Memory mode</h3>
<p>The algorithm can run in two modes: in internal memory, which means that it keeps all necessary data structures in memory during the computation. And in external memory, which means that the data structures are external, i.e. on disk. <i>r.viewshed</i> decides which mode to run in using the amount of main memory specified by the user. The internal mode is (much) faster than the external mode.</p>
<p>Ideally, the user should specify on the command line the amount of physical memory that is free for the program to use. Underestimating the memory may result in <i>r.viewshed</i> running in external mode instead of internal, which is slower. Overestimating the amount of free memory may result in <i>r.viewshed</i> running in internal mode and using virtual memory, which is slower than the external mode.</p> <h3>The algorithm</h3>
<p><i>r.viewshed</i> uses the following model for determining visibility: The height of a cell is assumed to be variable, and the actual height of a point falling into a cell, but not identical the cell center, is interpolated. Thus the terrain is viewed as a smooth surface. Two points are visible to each other if their line-of-sight does not intersect the terrain. The height for an arbitrary point x in the terrain is interpolated from the 4 surrounding neighbours. This means that this model does a bilinear interpolation of heights. This model is suitable for both low and high resolution rasters as well as terrain with flat and steep slopes.</p>
<p>The core of the algorithm is determining, for each cell, the line-of-sight and its intersections with the cells in the terrain. For a (square) grid of <i>n</i> cells, there can be <i>O(n</i> <i>1/2)</i> cells that intersect the LOS. If we test every single such cell for every point in the grid, this adds up to <i>O(n3/2)</i> tests. We can do all these tests faster if we re-use information from one point to the next (two grid points that are close to each other will be intersected by a lot of the same points) and organize the computation differently.</p>
<p>More precisely, the algorithm uses a technique called <i>line</i> <i>sweeping</i>: It considers a half-line centered at the viewpoint, and rotates it radially around the viewpoint, 360 degrees. During the sweep it keeps track of all the cells that intersect the sweep line at that time; These are called the <i>active</i> cells. A cell has 3 associated events: when it is first met by the sweep line and inserted into the active structure; when it is last met by the sweep line and deleted from the active structure; and when the sweep line passes over its centerpoint, at which time its visibility is determined. To determine the visibility of a cell all cells that intersect the line-of-sight must be active, so they are in the active structure. The algorithm looks at all the active cells that are between the point and the viewpoint, and finds the maximum gradient among these. If the cell’s gradient is higher, it is marked as visible, whereas if it is lower, it is marked as invisible.</p>
<p>For a (square) raster of <i>n</i> point in total, the standard viewshed algorithm uses <i>O(n sqrt(n))= O(n3/2)</i> time, while the sweep-line algorithm uses <i>O(n lg n)</i> time. This algorithm is efficient in terms of CPU operations and can be also made efficient in terms of I/O-operations. For all details see the REFERENCES below.</p>

<table> <tr> <td></td> <td> </td> <td></td> </tr> <tr> <td>The sweep-line.</td> <td> </td> <td>The active cells.</td> </tr>
</table> <h2>EXAMPLES</h2>
<p>Using the North Carolina dataset: Compute viewshed from a observation point (coordinates: 638728.087167, 220609.261501) which is 5 meters above ground: <br/>
</p>
<pre>g.region raster=elev_lid792_1m -p
r.viewshed input=elev_lid792_1m output=elev_lid792_1m_viewshed coordinates=638728,220609 observer_elevation=5.0
</pre><p><i>Viewshed shown on shaded terrain (observer position in the north-east quadrant with white dot; 5m above ground)</i> Using the Spearfish dataset: calculating the viewpoint from top of a mountain: <br/>
</p>
<pre>g.region raster=elevation.10m
r.viewshed input=elevation.10m output=viewshed coordinates=598869,4916642 memory=800
</pre> <h2>REFERENCES</h2> <ul> <li>Computing Visibility on Terrains in External Memory. Herman Haverkort, Laura Toma and Yi Zhuang. In <i>ACM Journal on Experimental</i> <i>Algorithmics (JEA)</i> 13 (2009).</li> <li>Computing Visibility on Terrains in External Memory. Herman Haverkort, Laura Toma and Yi Zhuang. In the <i>Proceedings of the 9th Workshop on</i> <i>Algorithm Engineering and Experiments / Workshop on Analytic Algorithms</i> <i>and Combinatorics (ALENEX/ANALCO 2007)</i>.</li>
</ul> <h2>SEE ALSO</h2>
<p><i></i> <i>r.mapcalc</i> <i></i></p> <h2>AUTHORS</h2>
<p>Laura Toma (Bowdoin College): ltoma@bowdoin.edu</p>
<p>Yi Zhuang (Carnegie-Mellon University): yzhuang@andrew.cmu.edu</p>
<p>William Richard (Bowdoin College): willster3021@gmail.com </p>
<p>Markus Metz</p> <h2>SOURCE CODE</h2>
<p>Available at: r.viewshed source code (history)</p>
<p>Latest change: Friday Apr 17 01:04:26 2026 in commit: 32a143358df26b2e518b03c7e0d79541e8d1e5b1</p>
<p>Main index | Raster index | Topics index | Keywords index | Graphical index | Full index</p>
<p>© 2003-2026 GRASS Development Team, GRASS 8.5.0 Reference Manual</p>
