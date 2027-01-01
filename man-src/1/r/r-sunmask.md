---
title: "r.sunmask(1)"
name: "r-sunmask"
section: "1"
letter: "r"
url: "/docs/linux/man/1-r-sunmask/"
description: "r.sunmask – Calculates cast shadow areas from sun position and elevation raster map. Either exact sun position (A) is specified, or date/time to calculate the sun position (B) by r.sunmask itself."
---

<p><i></i><b>r.sunmask</b> - Calculates cast shadow areas from sun position and elevation raster map. <br/> Either exact sun position (A) is specified, or date/time to calculate the sun position (B) by r.sunmask itself.</p> <h2>KEYWORDS</h2>
<p>raster, solar, sun position, shadow</p> <h2>SYNOPSIS</h2>
<p>r.sunmask r.sunmask --help r.sunmask [-zsg] elevation=name [output=name] [altitude=float] [azimuth=float] [year=integer] [month=integer] [day=integer] [hour=integer] [minute=integer] [second=integer] [timezone=integer] [east=value] [north=value] [--overwrite] [--help] [--verbose] [--quiet] [--ui]</p><h3>Flags:</h3><dl> 
<dt><b>-z</b></dt> 
<dd>Do not ignore zero elevation</dd> 
<dt><b>-s</b></dt> 
<dd>Calculate sun position only and exit</dd> 
<dt><b>-g</b></dt> 
<dd>Print the sun position output in shell script style</dd> 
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
<dt><b>elevation</b>=<i>name</i> <b>[required]</b></dt> 
<dd>Name of input elevation raster map</dd> 
<dt><b>output</b>=<i>name</i></dt> 
<dd>Name for output raster map</dd> 
<dt><b>altitude</b>=<i>float</i></dt> 
<dd>Altitude of the sun in degrees above the horizon (A) <br/> Options: <i>0-89.999</i></dd> 
<dt><b>azimuth</b>=<i>float</i></dt> 
<dd>Azimuth of the sun in degrees from north (A) <br/> Options: <i>0-360</i></dd> 
<dt><b>year</b>=<i>integer</i></dt> 
<dd>Year (B) <br/> Options: <i>1950-2050</i></dd> 
<dt><b>month</b>=<i>integer</i></dt> 
<dd>Month (B) <br/> Options: <i>0-12</i></dd> 
<dt><b>day</b>=<i>integer</i></dt> 
<dd>Day (B) <br/> Options: <i>0-31</i></dd> 
<dt><b>hour</b>=<i>integer</i></dt> 
<dd>Hour (B) <br/> Options: <i>0-24</i></dd> 
<dt><b>minute</b>=<i>integer</i></dt> 
<dd>Minutes (B) <br/> Options: <i>0-60</i></dd> 
<dt><b>second</b>=<i>integer</i></dt> 
<dd>Seconds (B) <br/> Options: <i>0-60</i> <br/> Default: <i>0</i></dd> 
<dt><b>timezone</b>=<i>integer</i></dt> 
<dd>Timezone <br/> East positive, offset from GMT, also use to adjust daylight savings</dd> 
<dt><b>east</b>=<i>value</i></dt> 
<dd>Easting coordinate (point of interest) <br/> Default: map center</dd> 
<dt><b>north</b>=<i>value</i></dt> 
<dd>Northing coordinate (point of interest) <br/> Default: map center</dd>
</dl><h2>DESCRIPTION</h2>
<p><i>r.sunmask</i> creates an output map layer based on an input elevation raster map layer and the position of the sun. The output map layer contains the cast shadow areas resulting from sunlight and elevation. The user can either specify the sun position directly or the module calculates it from given location and date/time parameters using the SOLPOS (Solar and Moon Position Algorithm) developed by the National Renewable Energy Laboratory (NREL). SOLPOS operates in two modes, either</p> <ul> <li>(A) parameters to specify the exact known position of the sun, or</li> <li>(B) parameters to specify the date/time for the sun position calculation by <i>r.sunmask</i> itself</li>
</ul><p>must be used.</p><p>The module performs sunset/sunrise checks and refraction correction for sun position calculation. Local coordinate systems are internally transformed to latitude/longitude for the SOLPOS algorithm. Elevation is not taken into account for sunset/sunrise calculations.</p>
<p>The solar zenith angle (&quot;sun angle above horizon&quot;) is defined as the angle between the horizon and the vertical (directly overhead or zenith). Its values can range from 90°, when the sun is directly overhead, to 0°, when the sun is on the horizon. Values lower than 0° indicate that the sun is below the horizon.</p>
<p>The solar azimuth angle (&quot;sun azimuth&quot;) defines the direction of the sun. It is the angle between north and the projection of the sun’s rays onto the horizontal plane. This angle is measured in a clockwise direction and can vary between 0° and 360°. Specifically, an azimuth of 0° means the sun is in the north, 90° in the east, 180° in the south and 270° in the west.</p> <h2>NOTES</h2>
<p><i>r.sunmask</i> and daylight saving time: Instead of converting the local time to GMT, the SOLPOS algorithm uses what is known as Local Standard Time, which is generally defined as an offset from GMT. So the key is the offset from GMT, which is the solpos Time Zone parameter. If the user specifies clock time (different for winter and summer), s/he would have to change the Time Zone parameter in <i>r.sunmask</i> (<b>timezone</b> parameter) seasonally. See also Daylight saving time by region and country.</p>
<p>Note: In latitude/longitude projects the position coordinates pair (east/west) has to be specified in decimal degree (not DD:MM:SS). If not specified, the map center’s coordinates will be used. Also <i>g.region -l</i> displays the map center’s coordinates in latitude/longitude (or <i>g.region -c</i> in the actual coordinate system).</p>
<p>Note for module usage with the <i>-g</i> flag, when performing calculations close to sunset/sunrise: <br/>
</p>
<pre> [...]
 sunangleabovehorizont=0.434240
 sunrise=07:59:19
 sunset=16:25:17
 Time (07:59:02) is before sunrise (07:59:19)!
 WARNING: Nothing to calculate. Please verify settings.
 No map calculation requested. Finished.
</pre><p>In above calculation it appears to be a mistake as the program indicates that we are before sunrise while the <i>sun angle above horizon</i> is already positive. The reason is that <i>sun angle above horizon</i> is calculated with correction for atmosphere refraction while <i>sunrise</i> and <i>sunset</i> are calculated <b>without</b> correction for atmosphere refraction. The output without <i>-g</i> flag contains related indications.</p><h2>EXAMPLE</h2>
<p>Example for North Carolina sample data set for the calculation of sun position angles and more: <br/>
</p>
<pre># set the region to a place near Raleigh (NC)
g.region raster=elev_lid792_1m -p
# compute only sun position and no output map
r.sunmask -s elev_lid792_1m year=2012 month=2 \
          day=22 hour=10 minute=30 timezone=-5
Using map center coordinates: 638650.000000 220375.000000
Calculating sun position... (using solpos (V. 11 April 2001) from NREL)
2012/02/22, daynum: 53, time: 10:30:00 (decimal time: 10.500000)
long: -78.678856, lat: 35.736160, timezone: -5.000000
Solar position: sun azimuth: 143.006409, sun angle above horz. (refraction corrected): 36.233879
Sunrise time (without refraction): 06:58:11
Sunset time  (without refraction): 17:58:47
# with -g flag, useful for eval() shell function
r.sunmask -s -g elev_lid792_1m  year=2012 month=2 \
          day=22 hour=10 minute=30 timezone=-5
Using map center coordinates: 638650.000000 220375.000000
Calculating sun position... (using solpos (V. 11 April 2001) from NREL)
date=2012/02/22
daynum=53
time=10:30:00
decimaltime=10.500000
longitudine=-78.678856
latitude=35.736160
timezone=-5.000000
sunazimuth=143.006409
sunangleabovehorizon=36.233879
sunrise=06:58:11
sunset=17:58:47
</pre> <h2>Acknowledgements</h2>
<p>Acknowledgements: National Renewable Energy Laboratory for their SOLPOS 2.0 sun position algorithm.</p> <h2>SEE ALSO</h2>
<p><i></i> <i>g.region,</i> <i>r.sun,</i> <i>r.sunhours,</i> <i>r.slope.aspect</i> <i></i></p> <h2>AUTHORS</h2>
<p>Janne Soimasuo, Finland, 1994 <br/> update to FP by Huidae Cho, 2001 <br/> SOLPOS algorithm feature added by Markus Neteler, 2001</p> <h2>SOURCE CODE</h2>
<p>Available at: r.sunmask source code (history)</p>
<p>Latest change: Friday Feb 07 19:16:09 2025 in commit: a82a39f673b97fafcfce1604dc3e6015cb96487a</p>
<p>Main index | Raster index | Topics index | Keywords index | Graphical index | Full index</p>
<p>© 2003-2026 GRASS Development Team, GRASS 8.5.0 Reference Manual</p>
