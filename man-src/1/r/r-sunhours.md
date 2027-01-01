---
title: "r.sunhours(1)"
name: "r-sunhours"
section: "1"
letter: "r"
url: "/docs/linux/man/1-r-sunhours/"
description: "r.sunhours – Calculates solar elevation, solar azimuth, and sun hours. Solar elevation: the angle between the direction of the geometric center of the sun’s apparent disk and the (idealized) horizon. Solar azimuth..."
---

<p><i></i><b>r.sunhours</b> - Calculates solar elevation, solar azimuth, and sun hours. <br/> Solar elevation: the angle between the direction of the geometric center of the sun’s apparent disk and the (idealized) horizon. Solar azimuth: the angle from due north in clockwise direction.</p> <h2>KEYWORDS</h2>
<p>raster, solar, sun energy, sun position</p> <h2>SYNOPSIS</h2>
<p>r.sunhours r.sunhours --help r.sunhours [-ts] [elevation=name] [azimuth=name] [sunhour=name] year=integer [month=integer] day=integer [hour=integer] [minute=integer] [second=integer] [--overwrite] [--help] [--verbose] [--quiet] [--ui]</p><h3>Flags:</h3><dl> 
<dt><b>-t</b></dt> 
<dd>Time is local sidereal time, not Greenwich standard time</dd> 
<dt><b>-s</b></dt> 
<dd>Do not use SOLPOS algorithm of NREL</dd> 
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
<dt><b>elevation</b>=<i>name</i></dt> 
<dd>Output raster map with solar elevation angle <br/> Name for output raster map</dd> 
<dt><b>azimuth</b>=<i>name</i></dt> 
<dd>Output raster map with solar azimuth angle <br/> Name for output raster map</dd> 
<dt><b>sunhour</b>=<i>name</i></dt> 
<dd>Output raster map with sunshine hours <br/> Sunshine hours require SOLPOS use and Greenwich standard time</dd> 
<dt><b>year</b>=<i>integer</i> <b>[required]</b></dt> 
<dd>Year <br/> Options: <i>1950-2050</i></dd> 
<dt><b>month</b>=<i>integer</i></dt> 
<dd>Month <br/> If not given, day is interpreted as day of the year <br/> Options: <i>1-12</i></dd> 
<dt><b>day</b>=<i>integer</i> <b>[required]</b></dt> 
<dd>Day <br/> Options: <i>1-366</i></dd> 
<dt><b>hour</b>=<i>integer</i></dt> 
<dd>Hour <br/> Options: <i>0-24</i> <br/> Default: <i>12</i></dd> 
<dt><b>minute</b>=<i>integer</i></dt> 
<dd>Minutes <br/> Options: <i>0-60</i> <br/> Default: <i>0</i></dd> 
<dt><b>second</b>=<i>integer</i></dt> 
<dd>Seconds <br/> Options: <i>0-60</i> <br/> Default: <i>0</i></dd>
</dl><h2>DESCRIPTION</h2>
<p><i>r.sunhours</i> calculates sun elevation and sun azimuth angles for the given time of day and each grid cell in the current region. Additionally, the photoperiod (sunshine hours on flat terrain) can be calculated.</p>
<p>Sun elevation, height, height angle, or solar altitude angle is the angle in degrees between the horizon and a line that points from the site towards the centre of the sun.</p>
<p>The sun azimuth angle is here defined as the azimuth angle in degrees of the sun from due north in a clockwise direction.</p>
<p>The time used here is defined such that 12:00 (high noon) is the time when the sun has reached its highest point in the sky at the current site, unless the <i>-t</i> flag is used in which case time is interpreted as Greenwich standard time.</p>
<p>If a <i>sunhour</i> output map is specified, the module calculates sunshine hours for the given day. This option requires both Greenwhich standard time and the use of the SOLPOS algorithm by NREL.</p> <h2>NOTES</h2>
<p>To consider also cast shadow effects of the terrain, <i>r.sun</i> has to be used.</p> <h2>EXAMPLES</h2> <h3>Calculating a sun elevation angle map</h3>
<p>Calculate the sun elevation angle map for 2010-10-11 at 14:00h solar time: <br/>
</p>
<pre># set computational region to North Carolina state extent
g.region n=318500 s=-16000 w=124000 e=963000 res=500 -p
r.sunhours elevation=sun_elev year=2010 month=10 day=11 hour=14 minute=00
# visualize
d.mon wx0
d.rast sun_elev
d.vect nc_state type=boundary
d.legend sun_elev -s
</pre>
<p><i>Sun angle map (in degree) of North Carolina for the 2010-10-11 at 14:00h solar time</i></p> <h3>Calculate map of photoperiod (insolation time)</h3>
<p>Calculate photoperiod of day-of-year 001 (1st January) of 2012 for the current computational region, ignoring cast shadow effects of the terrain: <br/>
</p>
<pre>g.region -p
r.sunhours sunhour=photoperiod_doy_001 year=2012 day=1
</pre> <h2>Acknowledgements</h2>
<p>Acknowledgements: National Renewable Energy Laboratory for their SOLPOS 2.0 sun position algorithm.</p> <h2>SEE ALSO</h2>
<p><i></i> <i>g.region,</i> <i>r.sun,</i> <i>r.sunmask</i> <i></i></p> <h2>AUTHOR</h2>
<p>Markus Metz</p> <h2>SOURCE CODE</h2>
<p>Available at: r.sunhours source code (history)</p>
<p>Latest change: Friday Feb 07 19:16:09 2025 in commit: a82a39f673b97fafcfce1604dc3e6015cb96487a</p>
<p>Main index | Raster index | Topics index | Keywords index | Graphical index | Full index</p>
<p>© 2003-2026 GRASS Development Team, GRASS 8.5.0 Reference Manual</p>
