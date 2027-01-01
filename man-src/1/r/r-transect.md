---
title: "r.transect(1)"
name: "r-transect"
section: "1"
letter: "r"
url: "/docs/linux/man/1-r-transect/"
description: "r.transect – Outputs raster map layer values lying along user defined transect line(s)."
---

<p><i></i><b>r.transect</b> - Outputs raster map layer values lying along user defined transect line(s).</p> <h2>KEYWORDS</h2>
<p>raster, profile, transect</p> <h2>SYNOPSIS</h2>
<p>r.transect r.transect --help r.transect [-g] map=name line=east,north,azimuth,distance[,east,north,azimuth,distance,...] [null_value=string] [--help] [--verbose] [--quiet] [--ui]</p><h3>Flags:</h3><dl> 
<dt><b>-g</b></dt> 
<dd>Output easting and northing in first two columns of four column output</dd> 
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
<dd>Raster map to be queried</dd> 
<dt><b>line</b>=<i>east,north,azimuth,distance[,</i><i>east,north,azimuth,distance</i>,...] <b>[required]</b></dt> 
<dd>Transect definition</dd> 
<dt><b>null_value</b>=<i>string</i></dt> 
<dd>String representing NULL value <br/> Default: <i>*</i></dd>
</dl><h2>DESCRIPTION</h2>
<p><i>r.transect</i> outputs, in ASCII, the values in a raster map which lie along one or more user-defined transect lines. The transects are described by their starting coordinates, azimuth, and distance.</p>
<p>The <b>line</b> parameter is a definition of (each) transect line, specified by the geographic coordinates of its starting point (<i>easting,</i> <i>northing</i>), the angle and direction of its travel (<i>azimuth</i>), and its distance (<i>distance</i>).</p>
<p>The <i>azimuth</i> is an angle, in degrees, measured to the east of north. The <i>distance</i> is in map units (meters for a metered database, like UTM).</p>
<p>The <b>null</b> parameter can optionally be set to change the character string representing null values.</p> <h2>NOTES</h2>
<p>This program is a front-end to the <i></i> <i>r.profile</i> program. It simply converts the azimuth and distance to an ending coordinate and then runs <i></i> <i>r.profile</i>. There once were <b>width=</b> and <b>result=</b><i>raw|median|average</i> options which are not currently implemented.</p> <h2>SEE ALSO</h2>
<p><i></i> <i>r.profile,</i> <i>wxGUI profile tool</i> <i></i></p> <h2>AUTHOR</h2>
<p>Michael Shapiro, U.S. Army Construction Engineering Research Laboratory</p> <h2>SOURCE CODE</h2>
<p>Available at: r.transect source code (history)</p>
<p>Latest change: Thursday May 08 20:58:05 2025 in commit: 4144ba81fa125e1549fc52e1cf5feb4fa004be8b</p>
<p>Main index | Raster index | Topics index | Keywords index | Graphical index | Full index</p>
<p>© 2003-2026 GRASS Development Team, GRASS 8.5.0 Reference Manual</p>
