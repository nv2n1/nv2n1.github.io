---
title: "r.spread(1)"
name: "r-spread"
section: "1"
letter: "r"
url: "/docs/linux/man/1-r-spread/"
description: "r.spread – Simulates elliptically anisotropic spread. Generates a raster map of the cumulative time of spread, given raster maps containing the rates of spread (ROS), the ROS directions and the spread origins. It..."
---

<p><i></i><b>r.spread</b> - Simulates elliptically anisotropic spread. <br/> Generates a raster map of the cumulative time of spread, given raster maps containing the rates of spread (ROS), the ROS directions and the spread origins. It optionally produces raster maps to contain backlink UTM coordinates for tracing spread paths. Usable for fire spread simulations.</p> <h2>KEYWORDS</h2>
<p>raster, fire, spread, hazard, model</p> <h2>SYNOPSIS</h2>
<p>r.spread r.spread --help r.spread [-si] base_ros=string max_ros=string direction_ros=string start=string [spotting_distance=string] [wind_speed=string] [fuel_moisture=string] [least_size=odd int] [comp_dens=decimal] [init_time=int (&gt;= 0)] [lag=int (&gt;= 0)] [backdrop=string] output=string [x_output=string] [y_output=string] [--overwrite] [--help] [--verbose] [--quiet] [--ui]</p><h3>Flags:</h3><dl> 
<dt><b>-s</b></dt> 
<dd>Consider spotting effect (for wildfires)</dd> 
<dt><b>-i</b></dt> 
<dd>Use start raster map values in output spread time raster map <br/> Designed to be used with output of previous run of r.spread when computing spread iteratively. The values in start raster map are considered as time. Allowed values in raster map are from zero to the value of init_time option. If not enabled, init_time is used in the area of start raster map</dd> 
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
<dt><b>base_ros</b>=<i>string</i> <b>[required]</b></dt> 
<dd>Raster map containing base ROS (cm/min) <br/> Name of an existing raster map layer in the user’s current mapset search path containing the ROS values in the directions perpendicular to maximum ROSes’ (cm/minute). These ROSes are also the ones without the effect of directional factors.</dd> 
<dt><b>max_ros</b>=<i>string</i> <b>[required]</b></dt> 
<dd>Raster map containing maximal ROS (cm/min) <br/> Name of an existing raster map layer in the user’s current mapset search path containing the maximum ROS values (cm/minute).</dd> 
<dt><b>direction_ros</b>=<i>string</i> <b>[required]</b></dt> 
<dd>Raster map containing directions of maximal ROS (degree) <br/> Name of an existing raster map layer in the user’s current mapset search path containing directions of the maximum ROSes, clockwise from north (degree).</dd> 
<dt><b>start</b>=<i>string</i> <b>[required]</b></dt> 
<dd>Raster map containing starting sources <br/> Name of an existing raster map layer in the user’s current mapset search path containing starting locations of the spread phenomenon. Any positive integers in this map are recognized as starting sources (seeds).</dd> 
<dt><b>spotting_distance</b>=<i>string</i></dt> 
<dd>Raster map containing maximal spotting distance (m, required with -s) <br/> Name of an existing raster map layer in the user’s current mapset search path containing the maximum potential spotting distances (meters).</dd> 
<dt><b>wind_speed</b>=<i>string</i></dt> 
<dd>Raster map containing midflame wind speed (ft/min, required with -s) <br/> Name of an existing raster map layer in the user’s current mapset search path containing wind velocities at half of the average flame height (feet/minute).</dd> 
<dt><b>fuel_moisture</b>=<i>string</i></dt> 
<dd>Raster map containing fine fuel moisture of the cell receiving a spotting firebrand (%, required with -s) <br/> Name of an existing raster map layer in the user’s current mapset search path containing the 1-hour (&lt;.25&quot;) fuel moisture (percentage content multiplied by 100).</dd> 
<dt><b>least_size</b>=<i>odd int</i></dt> 
<dd>Basic sampling window size needed to meet certain accuracy (3) <br/> An odd integer ranging 3 - 15 indicating the basic sampling window size within which all cells will be considered to see whether they will be reached by the current spread cell. The default number is 3 which means a 3x3 window. <br/> Options: <i>3, 5, 7, 9, 11, 13, 15</i></dd> 
<dt><b>comp_dens</b>=<i>decimal</i></dt> 
<dd>Sampling density for additional computing (range: 0.0 - 1.0 (0.5)) <br/> A decimal number ranging 0.0 - 1.0 indicating additional sampling cells will be considered to see whether they will be reached by the current spread cell. The closer to 1.0 the decimal number is, the longer the program will run and the higher the simulation accuracy will be. The default number is 0.5.</dd> 
<dt><b>init_time</b>=<i>int (&gt;= 0)</i></dt> 
<dd>Initial time for current simulation (0) (min) <br/> A non-negative number specifying the initial time for the current spread simulation (minutes). This is useful when multiple phase simulation is conducted. The default time is 0. <br/> Default: <i>0</i></dd> 
<dt><b>lag</b>=<i>int (&gt;= 0)</i></dt> 
<dd>Simulating time duration LAG (fill the region) (min) <br/> A non-negative integer specifying the simulating duration time lag (minutes). The default is infinite, but the program will terminate when the current geographic region/mask has been filled. It also controls the computational time, the shorter the time lag, the faster the program will run.</dd> 
<dt><b>backdrop</b>=<i>string</i></dt> 
<dd>Name of raster map as a display backdrop <br/> Name of an existing raster map layer in the user’s current mapset search path to be used as the background on which the &quot;live&quot; movement will be shown.</dd> 
<dt><b>output</b>=<i>string</i> <b>[required]</b></dt> 
<dd>Raster map to contain output spread time (min) <br/> Name of the new raster map layer to contain the results of the cumulative spread time needed for a phenomenon to reach each cell from the starting sources (minutes).</dd> 
<dt><b>x_output</b>=<i>string</i></dt> 
<dd>Name of raster map to contain X back coordinates <br/> Name of the new raster map layer to contain the results of backlink information in UTM easting coordinates for each cell.</dd> 
<dt><b>y_output</b>=<i>string</i></dt> 
<dd>Name of raster map to contain Y back coordinates <br/> Name of the new raster map layer to contain the results of backlink information in UTM northing coordinates for each cell.</dd>
</dl><h2>DESCRIPTION</h2>
<p><i>r.spread</i> is part of the wildfire simulation toolset. Preparational steps for the fire simulation are the calculation of the rate of spread (ROS) with <i>r.ros</i>, and the creating of spread map with <i>r.spread</i>. Eventually, the fire path(s) based on starting point(s) are calculated with <i>r.spreadpath</i>.</p>
<p>Spread phenomena usually show uneven movement over space. Such unevenness is due to two reasons:</p>
<dl> 
<dt><b>1</b></dt> 
<dd>the uneven conditions from location to location, which can be called <i>spatial heterogeneity</i>, and</dd> 
<dt><b>2</b></dt> 
<dd>the uneven conditions in different directions, which can be called <i>anisotropy</i>.</dd>
</dl>
<p>The anisotropy of spread occurs when any of the determining factors have directional components. For example, wind and topography cause anisotropic spread of wildfires.</p>
<p>One of the simplest spatial heterogeneous and anisotropic spread is elliptical spread, in which, each local spread shape can be thought as an ellipse. In a raster setting, cell centers are foci of the spread ellipses, and the spread phenomenon moves fastest toward apogees and slowest to perigees. The sizes and shapes of spread ellipses may vary cell by cell. So the overall spread shape is commonly not an ellipse.</p>
<p><i>r.spread</i>simulates elliptically anisotropic spread phenomena, given three raster map layers about ROS (base ROS, maximum ROS and direction of the maximum ROS) plus a raster map layer showing the starting sources. These ROS layers define unique ellipses for all cell locations in the current computational region as if each cell center was a potential spread origin. For some wildfire spread, these ROS layers can be generated by another GRASS raster program r.ros. The actual locations reached by a spread event are constrained by the actual spread origins and the elapsed spread time.</p>
<p><i>r.spread</i>optionally produces raster maps to contain backlink UTM coordinates for each raster cell of the spread time map. The spread paths can be accurately traced based on the backlink information by <i>r.spreadpath</i> module.</p>
<p>Part of the spotting function in r.spread is based on Chase (1984) and Rothermel (1983). More information on <i>r.spread</i>, <i>r.ros</i> and <i>r.spreadpath</i> can be found in Xu (1994).</p>
<p>Options spot_dist, w_speed and f_mois must all be given if the -s (spotting) flag is used.</p> <h2>EXAMPLE</h2>
<p>Assume we have inputs, the following simulates a spotting- involved wildfire and generates three raster maps to contain spread time, backlink information in UTM northing and easting coordinates: <br/>
</p>
<pre>r.spread -s max=my_ros.max dir=my_ros.maxdir base=my_ros.base \
    start=fire_origin spot_dist=my_ros.spotdist w_speed=wind_speed \
    f_mois=1hour_moisture output=my_spread \
    x_output=my_spread.x y_output=my_spread.y
</pre> <h2>NOTES</h2>
<p>1. <i>r.spread</i> is a specific implementation of the shortest path algorithm. <i>r.cost</i> module served as the starting point for the development of <i>r.spread</i>. One of the major differences between the two programs is that <i>r.cost</i> only simulates <i>isotropic</i> spread while <i>r.spread</i> can simulate <i>elliptically anisotropic</i> spread, including isotropic spread as a special case.</p>
<p>2. Before running r.spread, the user should prepare the ROS (base, max and direction) maps using appropriate models. For some wildfire spread, the <i>r.ros</i> module based on Rothermel’s fire equation does such work. The combination of the two forms a simulation of wildfire spread.</p>
<p>3. The relationship of the start map and ROS maps should be logically correct, i.e. a starting source (a positive value in the start map) should not be located in a spread <i>barrier</i> (zero value in the ROS maps). Otherwise the program refuses to run.</p>
<p>4. <i>r.spread</i> uses the current computational region settings. The output map layer will not go outside the boundaries set in the region, and will not be influenced by starting sources outside. So any change of the current region may influence the output. The recommendation is to use slightly larger region than needed. Refer to <i>g.region</i> to set an appropriate computational region.</p>
<p>5. The user should be sure that the inputs to <i>r.spread</i> are in proper units.</p>
<p>6. <i>r.spread</i> is a computationally intensive program. The user may need to choose appropriate size of the computational region and resolution.</p>
<p>7. A low and medium (i.e. &lt;= 0.5) sampling density can improve accuracy for elliptical simulation significantly, without adding significantly extra running time. Further increasing the sample density will not gain much accuracy while requiring greatly additional running time.</p> <h2>REFERENCES</h2> <ul> <li>Chase, Carolyn, H., 1984, Spotting distance from wind-driven surface fires -- extensions of equations for pocket calculators, US Forest Service, Res. Note INT-346, Ogden, Utah.</li> <li>Rothermel, R. C., 1983, How to predict the spread and intensity of forest and range fires. US Forest Service, Gen. Tech. Rep. INT-143. Ogden, Utah.</li> <li>Xu, Jianping, 1994, Simulating the spread of wildfires using a geographic information system and remote sensing, Ph. D. Dissertation, Rutgers University, New Brunswick, New Jersey (ref).</li>
</ul> <h2>SEE ALSO</h2>
<p><i></i> <i>r.cost,</i> <i>r.mask,</i> <i>r.ros,</i> <i>r.spreadpath</i> <i></i> Sample data download: firedemo.sh (run this script within the &quot;Fire simulation data set&quot; project).</p> <h2>AUTHORS</h2>
<p>Jianping Xu and Richard G. Lathrop, Jr., Center for Remote Sensing and Spatial Analysis, Rutgers University.</p> <h2>SOURCE CODE</h2>
<p>Available at: r.spread source code (history)</p>
<p>Latest change: Tuesday Jun 24 05:57:51 2025 in commit: 801e552cdaf8ef40f8760dbbcc5a4a5b83b14d40</p>
<p>Main index | Raster index | Topics index | Keywords index | Graphical index | Full index</p>
<p>© 2003-2026 GRASS Development Team, GRASS 8.5.0 Reference Manual</p>
