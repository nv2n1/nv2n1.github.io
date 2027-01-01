---
title: "r.ros(1)"
name: "r-ros"
section: "1"
letter: "r"
url: "/docs/linux/man/1-r-ros/"
description: "r.ros – Generates rate of spread raster maps. Generates three, or four raster map layers showing the base (perpendicular) rate of spread (ROS), the maximum (forward) ROS, the direction of the maximum ROS, and..."
---

<p><i></i><b>r.ros</b> - Generates rate of spread raster maps. <br/> Generates three, or four raster map layers showing the base (perpendicular) rate of spread (ROS), the maximum (forward) ROS, the direction of the maximum ROS, and optionally the maximum potential spotting distance for fire spread simulation.</p> <h2>KEYWORDS</h2>
<p>raster, fire, spread, rate of spread, hazard, model</p> <h2>SYNOPSIS</h2>
<p>r.ros r.ros --help r.ros model=name [moisture_1h=name] [moisture_10h=name] [moisture_100h=name] moisture_live=name [velocity=name] [direction=name] [slope=name] [aspect=name] [elevation=name] base_ros=name max_ros=name direction_ros=name [spotting_distance=name] [--overwrite] [--help] [--verbose] [--quiet] [--ui]</p><h3>Flags:</h3><dl> 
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
<dt><b>model</b>=<i>name</i> <b>[required]</b></dt> 
<dd>Raster map containing fuel models <br/> Name of an existing raster map layer in the user’s current mapset search path containing the standard fuel models defined by the USDA Forest Service. Valid values are 1-13; other numbers are recognized as barriers by r.ros.</dd> 
<dt><b>moisture_1h</b>=<i>name</i></dt> 
<dd>Raster map containing the 1-hour fuel moisture (%) <br/> Name of an existing raster map layer in the user’s current mapset search path containing the 1-hour (&lt;.25&quot;) fuel moisture (percentage content multiplied by 100).</dd> 
<dt><b>moisture_10h</b>=<i>name</i></dt> 
<dd>Raster map containing the 10-hour fuel moisture (%) <br/> Name of an existing raster map layer in the user’s current mapset search path containing the 10-hour (.25-1&quot;) fuel moisture (percentage content multiplied by 100).</dd> 
<dt><b>moisture_100h</b>=<i>name</i></dt> 
<dd>Raster map containing the 100-hour fuel moisture (%) <br/> Name of an existing raster map layer in the user’s current mapset search path containing the 100-hour (1-3&quot;) fuel moisture (percentage content multiplied by 100).</dd> 
<dt><b>moisture_live</b>=<i>name</i> <b>[required]</b></dt> 
<dd>Raster map containing live fuel moisture (%) <br/> Name of an existing raster map layer in the user’s current mapset search path containing live (herbaceous) fuel moisture (percentage content multiplied by 100).</dd> 
<dt><b>velocity</b>=<i>name</i></dt> 
<dd>Raster map containing midflame wind velocities (ft/min) <br/> Name of an existing raster map layer in the user’s current mapset search path containing wind velocities at half of the average flame height (feet/minute).</dd> 
<dt><b>direction</b>=<i>name</i></dt> 
<dd>Name of raster map containing wind directions (degree) <br/> Name of an existing raster map layer in the user’s current mapset search path containing wind direction, clockwise from north (degree).</dd> 
<dt><b>slope</b>=<i>name</i></dt> 
<dd>Name of raster map containing slope (degree) <br/> Name of an existing raster map layer in the user’s current mapset search path containing topographic slope (degree).</dd> 
<dt><b>aspect</b>=<i>name</i></dt> 
<dd>Raster map containing aspect (degree, CCW from E) <br/> Name of an existing raster map layer in the user’s current mapset search path containing topographic aspect, counterclockwise from east (GRASS convention) in degrees.</dd> 
<dt><b>elevation</b>=<i>name</i></dt> 
<dd>Raster map containing elevation (m, required for spotting) <br/> Name of an existing raster map layer in the user’s current mapset search path containing elevation (meters). Option is required from spotting distance computation (when spotting_distance option is provided)</dd> 
<dt><b>base_ros</b>=<i>name</i> <b>[required]</b></dt> 
<dd>Output raster map containing base ROS (cm/min) <br/> Base (perpendicular) rate of spread (ROS)</dd> 
<dt><b>max_ros</b>=<i>name</i> <b>[required]</b></dt> 
<dd>Output raster map containing maximal ROS (cm/min) <br/> The maximum (forward) rate of spread (ROS)</dd> 
<dt><b>direction_ros</b>=<i>name</i> <b>[required]</b></dt> 
<dd>Output raster map containing directions of maximal ROS (degree) <br/> The direction of the maximal (forward) rate of spread (ROS)</dd> 
<dt><b>spotting_distance</b>=<i>name</i></dt> 
<dd>Output raster map containing maximal spotting distance (m) <br/> The maximal potential spotting distance (requires elevation raster map to be provided).</dd>
</dl><h2>DESCRIPTION</h2>
<p><i>r.ros</i> is part of the wildfire simulation toolset. Preparational steps for the fire simulation are the calculation of the rate of spread (ROS) with <i>r.ros</i>, and the creating of spread map with <i>r.spread</i>. Eventually, the fire path(s) based on starting point(s) are calculated with <i>r.spreadpath</i>.</p>
<p><i>r.ros</i> is used for fire (wildfire) modeling. The input is fuel model and moisture and the outputs are rate of spread (ROS) values. The module generates the base ROS value, maximum ROS value, direction of the maximum ROS, and optionally the maximum potential spotting distance of wildfire for each raster cell in the current geographic region. These three or four raster map layers serve as inputs for the <i>r.spread</i> module which is the next step in fire simulation.</p>
<p>The <i>r.ros</i> module and two related modules <i>r.spread</i>, and <i>r.spreadpath</i> can be used not only for wildfire modeling but also generally to simulate other events where spread of something is involved and elliptical spread is appropriate.</p>
<p>The calculation of the two ROS values for each raster cell is based on the Fortran code by Pat Andrews (1983) of the Northern Forest Fire Laboratory, USDA Forest Service. The direction of the maximum ROS results from the vector addition of the forward ROS in wind direction and that in upslope direction. The spotting distance, if required, will be calculated by a separate function, spot_dist(), which is based on Lathrop and Xu (in preparation), Chase (1984) and Rothermel (1991). More information on <i>r.ros</i> and <i>r.spread</i> can be found in Xu (1994).</p>
<p>The <b>output</b> parameter is a basename (prefix) for all generated raster maps and each map gets a unique suffix:</p> <ul> <li>.base for the base (perpendicular) ROS (cm/minute)</li> <li>.max for the maximum (forward) ROS (cm/minute),</li> <li>.maxdir for the direction of the maximum ROS, clockwise from north (degree), and optionally</li> <li>.spotdist for the maximum potential spotting distance (meters).</li>
</ul> <p>So, if the output parameter is blackforest_ros, <i>r.ros</i> creates blackforest_ros.base, blackforest_ros.max, blackforest_ros.maxdir, and (optionally) blackforest_ros.spotdist raster maps.</p>
<p>If only one or two of the options <b>moisture_1h</b>, <b>moisture_10h</b>, and <b>moisture_100h</b> are given, the module will assign values to the missing option using the formula: <br/>
</p>
<pre>moisture_100h = moisture_10h + 1 = moisture_1h + 2
</pre><p>However, at least one of them should be given.</p><p>Options <b>velocity</b> and <b>direction</b> must be both given or both omitted. If none is given, the module will assume a no-wind condition.</p>
<p>Options <b>slope</b> and <b>aspect</b> must be also given together. If none is given, the module will assume a topographically flat condition. Option <b>elevation</b> must be given if <b>-s</b> (spotting) flag is used.</p> <h2>EXAMPLES</h2>
<p>Assume we have inputs, the following generates ROSes and spotting distances: <br/>
</p>
<pre>r.ros -s model=fire_model moisture_1h=1hour_moisture moisture_live=live_moisture \
    velocity=wind_speed direction=wind_direction \
    slope=slope aspect=aspect elevation=elevation output=ros
</pre> <h2>NOTES</h2>
<dl> 
<dt><b>1</b></dt> 
<dd><i>r.ros</i> is supposed to be run before running <i>r.spread</i> module. The combination of these two modules forms a simulation of the spread of wildfires.</dd> 
<dt><b>2</b></dt> 
<dd>The user should be sure that the inputs to <i>r.ros</i> are in proper units.</dd> 
<dt><b>3</b></dt> 
<dd>The output units for the base and maximum ROSes are in cm/minute rather than ft/minute, which is due to that a possible zero ft/minute base ROS value and a positive integer ft/minute maximum ROS would result in calculation failure in the <i>r.spread</i> module. As far as the user just use <i>r.ros</i> together with <i>r.spread</i>, there is no need to concern about these output units.</dd>
</dl> <h2>REFERENCES</h2> <ul> <li><b>Albini,</b> F. A., 1976, Computer-based models of wildland fire behavior: a user’s manual, USDA Forest Service, Intermountain Forest and Range Experiment Station, Ogden, Utah.</li> <li><b>Andrews</b>, P. L., 1986, BEHAVE: fire behavior prediction and fuel modeling system -- BURN subsystem, Part 1, USDA Forest Service, Intermountain Research Station, Gen. Tech. Rep. INT-194, Ogden, Utah.</li> <li><b>Chase</b>, Carolyn, H., 1984, Spotting distance from wind-driven surface fires -- extensions of equations for pocket calculators, US Forest Service, Res. Note INT-346, Ogden, Utah.</li> <li><b>Lathrop</b>, Richard G. and Jianping Xu, A geographic information system-based approach for calculating spotting distance. (in preparation)</li> <li><b>Rothermel</b>, R. E., 1972, A mathematical model for predicting fire spread in wildland fuels, USDA Forest Service, Intermountain Forest and Range Experiment Station, Res. Pap. INT-115, Ogden, Utah.</li> <li><b>Rothermel</b>, Richard, 1991, Predicting behavior and size of crown fires in the northern Rocky Mountains, US Forest Service, Res. Paper INT-438, Ogden, Utah.</li> <li><b>Xu</b>, Jianping, 1994, Simulating the spread of wildfires using a geographic information system and remote sensing, Ph. D. Dissertation, Rutgers University, New Brunswick, Jersey (ref).</li>
</ul> <h2>SEE ALSO</h2>
<p><i></i> <i>g.region,</i> <i>r.slope.aspect,</i> <i>r.spread,</i> <i>r.spreadpath</i> <i></i> Sample data download: firedemo.sh (run this script within the &quot;Fire simulation data set&quot; project).</p> <h2>AUTHOR</h2>
<p>Jianping Xu, Center for Remote Sensing and Spatial Analysis, Rutgers University.</p> <h2>SOURCE CODE</h2>
<p>Available at: r.ros source code (history)</p>
<p>Latest change: Monday Feb 09 18:47:00 2026 in commit: 8cec756bc3c21c1086ba7c09dfda94b6a0e82f04</p>
<p>Main index | Raster index | Topics index | Keywords index | Graphical index | Full index</p>
<p>© 2003-2026 GRASS Development Team, GRASS 8.5.0 Reference Manual</p>
