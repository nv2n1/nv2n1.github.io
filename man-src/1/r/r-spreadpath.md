---
title: "r.spreadpath(1)"
name: "r-spreadpath"
section: "1"
letter: "r"
url: "/docs/linux/man/1-r-spreadpath/"
description: "r.spreadpath – Recursively traces the least cost path backwards to cells from which the cumulative cost was determined."
---

<p><i></i><b>r.spreadpath</b> - Recursively traces the least cost path backwards to cells from which the cumulative cost was determined.</p> <h2>KEYWORDS</h2>
<p>raster, fire, cumulative costs</p> <h2>SYNOPSIS</h2>
<p>r.spreadpath r.spreadpath --help r.spreadpath x_input=name y_input=name [coordinates=east,north[,east,north,...]] output=name [--overwrite] [--help] [--verbose] [--quiet] [--ui]</p><h3>Flags:</h3><dl> 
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
<dt><b>x_input</b>=<i>name</i> <b>[required]</b></dt> 
<dd>Name of raster map containing back-path easting information</dd> 
<dt><b>y_input</b>=<i>name</i> <b>[required]</b></dt> 
<dd>Name of raster map containing back-path northing information</dd> 
<dt><b>coordinates</b>=<i>east,north[,</i><i>east,north</i>,...]</dt> 
<dd>The map E and N grid coordinates of starting points</dd> 
<dt><b>output</b>=<i>name</i> <b>[required]</b></dt> 
<dd>Name for output raster map</dd>
</dl><h2>DESCRIPTION</h2>
<p><i>r.spreadpath</i> is part of the wildfire simulation toolset. Preparational steps for the fire simulation are the calculation of the rate of spread (ROS) with <i>r.ros</i>, and the creating of spread map with <i>r.spread</i>. Eventually, the fire path(s) based on starting point(s) are calculated with <i>r.spreadpath</i>.</p>
<p><i>r.spreadpath</i> recursively traces the least cost path backwards to the origin, given backlink information input map layers and target locations from where paths are to be traced. The backlink information map layers record each cell’s backlink UTM northing (the y_input) and easting (the x_input) coordinates from which the cell’s cumulative cost was determined.</p>
<p>The backlink inputs can be generated from another GRASS raster program <i>r.spread</i>. One of the major applications of <i>r.spreadpath</i> along with <i>r.spread</i> is to accurately find the least cost corridors and/or paths on a raster setting. More information on <i>r.spread</i> and <i>r.spreadpath</i> can be found in Xu (1994).</p> <h2>Parameters:</h2>
<dl> 
<dt><b>x_input=</b><i>name</i> </dt> 
<dd>Name of input raster map layer containing backlink UTM easting coordinates.</dd> 
<dt><b>y_input=</b><i>name</i> </dt> 
<dd>Name of input raster map layer containing backlink UTM northing coordinates.</dd> 
<dt><b>coordinates =</b><i>x,y[,x,y,x,y, ...]</i> </dt> 
<dd>Each x,y coordinate pair gives the easting and northing (respectively) geographic coordinates of a target point from which to backwards trace the least cost path. As many points as desired can be entered by the user.</dd> 
<dt><b>output=</b><i>name</i> </dt> 
<dd>Name of raster map layer to contain output. Also can be used as the map layer of the input target points. If so used, the input target point map will be overwritten by the output.</dd>
</dl> <h2>REFERENCES</h2> <dl> 
<dt>•</dt> 
<dd>Xu, Jianping, 1994, Simulating the spread of wildfires using a geographic information system and remote sensing, Ph. D. Dissertation, Rutgers University, New Brunswick, New Jersey (ref).</dd>
</dl> <h2>SEE ALSO</h2>
<p><i></i> <i>r.spread,</i> <i>r.ros</i> <i></i> Sample data download: firedemo.sh (run this script within the &quot;Fire simulation data set&quot; project).</p> <h2>AUTHORS</h2>
<p>Jianping Xu and Richard G. Lathrop, Jr., Center for Remote Sensing and Spatial Analysis, Rutgers University.</p> <h2>SOURCE CODE</h2>
<p>Available at: r.spreadpath source code (history)</p>
<p>Latest change: Monday Feb 24 16:07:55 2025 in commit: 4ab71fd34113b347c3c86c736cd82ca0f6be1d4b</p>
<p>Main index | Raster index | Topics index | Keywords index | Graphical index | Full index</p>
<p>© 2003-2026 GRASS Development Team, GRASS 8.5.0 Reference Manual</p>
