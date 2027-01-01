---
title: "regcoords(7)"
name: "regcoords"
section: "7"
letter: "r"
url: "/docs/linux/man/7-regcoords/"
description: "RegCoords – Spatial Region Coordinates"
---

<p>RegCoords – Spatial Region Coordinates</p> <h2>SYNOPSIS</h2>
<p>This document describes the specification of coordinate systems, and the interpretation of coordinate values, for spatial region filtering.</p><h2>DESCRIPTION</h2>
<p><b>Pixel coordinate systems</b></p>
<p>The default coordinate system for regions is PHYSICAL, which means that region position and size values are taken from the original data. (Note that this is a change from the original IRAF/PROS implementation, in which the IMAGE coordinate system was the default.) PHYSICAL coordinates always refer to pixel positions on the original image (using IRAF LTM and LTV keywords). With PHYSICAL coordinates, if a set of coordinates specifies the position of an object in an original FITS file, the same coordinates will specify the same object in any FITS derived from the original. Physical coordinates are invariant with blocking of FITS files or taking sections of images, even when a blocked section is written to a new file.</p>
<p>Thus, although a value in pixels refers, by default, to the PHYSICAL coordinate system, you may specify that position values refer to the image coordinate system using the <b>global</b> or <b>local</b> properties commands:</p>

<pre>  global coordsys image
  circle 512 512 100
</pre>
<p>The <b>global</b> command changes the coordinate system for all regions that follow, while the <b>local</b> command changes the coordinate system only for the region immediately following:</p>

<pre>  local coordsys image
  circle 512 512 100
  circle 1024 1024 200
</pre>
<p>This changes the coordinate system only for the region that follows. In the above example, the second region uses the global coordinate system (PHYSICAL by default).</p>
<p><b>World Coordinate Systems</b></p>
<p>If World Coordinate System information is contained in the data file being filtered, it also is possible to define regions using a sky coordinate system. Supported systems include:</p>

<pre>  name                  description
  ----                  -----------
  PHYSICAL              pixel coords of original file using LTM/LTV
  IMAGE                 pixel coords of current file
  FK4, B1950            sky coordinate systems
  FK5, J2000            sky coordinate systems
  GALACTIC              sky coordinate systems
  ECLIPTIC              sky coordinate systems
  ICRS                  currently same as J2000
  LINEAR                linear wcs as defined in file
</pre>
<p>In addition, two mosaic coordinate systems have been defined that utilize the (evolving) IRAF mosaic keywords:</p>

<pre>  name                  description
  ----                  -----------
  AMPLIFIER             mosaic coords of original file using ATM/ATV
  DETECTOR              mosaic coords of original file using DTM/DTV
</pre>
<p>Again, to use one of these coordinate systems, the <b>global</b> or <b>local</b> properties commands are used:</p>

<pre>  global coordsys galactic
</pre>
<p><b>WCS Positions and Sizes</b></p>
<p>In addition to pixels, positional values in a WCS-enabled region can be specified using sexagesimal or degrees format:</p>

<pre>  position arguments    description
  ------------------    -----------
  [num]                 context-dependent (see below)
  [num]d                degrees
  [num]r                radians
  [num]p                physical pixels
  [num]i                image pixels
  [num]:[num]:[num]     hms for 'odd' position arguments
  [num]:[num]:[num]     dms for 'even' position arguments
  [num]h[num]m[num]s    explicit hms
  [num]d[num]m[num]s    explicit dms
</pre>
<p>If ':' is used as sexagesimal separator, the value is considered to be specifying hours/minutes/seconds if it is the first argument of a positional pair, and degrees/minutes/seconds for the second argument of a pair (except for galactic coordinates, which always use degrees):</p>

<pre>  argument      description
  -----------   -----------
  10:20:30.0    10 hours, 20 minutes, 30 seconds for 1st positional argument
                10 degrees, 20 minutes, 30 seconds for 2nd positional argument
  10h20m30.0    10 hours, 20 minutes, 30 seconds
  10d20m30.0    10 degrees, 20 minutes, 30 seconds
  10.20d        10.2 degrees
</pre>
<p>Similarly, the units of size values are defined by the formating character(s) attached to a number:</p>

<pre>  size arguments        description
  --------------        -----------
  [num]                 context-dependent (see below)
  [num]&quot;                arc seconds
  [num]'                arc minutes
  [num]d                degrees
  [num]r                radians
  [num]p                physical pixels
  [num]i                image pixels
</pre>
<p>For example:</p>

<pre>  argument      description
  -----------   -----------
  10            ten pixels
  10'           ten minutes of arc
  10&quot;           ten seconds of arc
  10d           ten degrees
  10p           ten pixels
  0.5r          half of a radian
</pre>
<p>An example of using sky coordinate systems follows:</p>

<pre>  global coordsys B1950
  -box 175.54d 20.01156d 10' 10'
  local coordsys J2000
  pie 179.57d 22.4d 0 360 n=4 &amp;&amp; annulus 179.57d 22.4d 3' 24' n=5
</pre>
<p>At the FK4 1950 coordinates 175.54d RA, 20.01156d DEC exclude a 10 minute by 10 minute box. Then at the FK5 2000 coordinates 179.57d RA 22.4d DEC draw a radial profile regions pattern with 4 quadrants and 5 annuli ranging from 3 minutes to 24 minutes in diameter. In this example, the default coordinate system is overridden by the commands in the regions spec.</p>
<p><b>NB: The Meaning of Pure Numbers Are Context Sensitive</b></p>
<p>When a &quot;pure number&quot; (i.e. one without a format directive such as 'd' for 'degrees') is specified as a position or size, its interpretation depends on the context defined by the 'coordsys' keyword. In general, the rule is:</p>
<p>All pure numbers have implied units corresponding to the current coordinate system.</p>
<p>If no coordinate system is explicitly specified, the default system is implicitly assumed to be PHYSICAL. In practice this means that for IMAGE and PHYSICAL systems, pure numbers are pixels. Otherwise, for all systems other than LINEAR, pure numbers are degrees. For LINEAR systems, pure numbers are in the units of the linear system. This rule covers both positions and sizes.</p>
<p>As a corollary, when a sky-formatted number is used with the IMAGE or PHYSICAL coordinate system (which includes the default case of no coordsys being specified), the formatted number is assumed to be in the units of the WCS contained in the current file. If no sky WCS is specified, an error results.</p>
<p>Examples:</p>

<pre>  circle(512,512,10)
  ellipse 202.44382d 47.181656d 0.01d 0.02d
</pre>
<p>In the absence of a specified coordinate system, the circle uses the default PHYSICAL units of pixels, while the ellipse explicitly uses degrees, presumably to go with the WCS in the current file.</p>

<pre> global coordsys=fk5 
 global color=green font=&quot;system 10 normal&quot;
 circle 202.44382 47.181656 0.01
 circle 202.44382 47.181656 10p
 ellipse(512p,512p,10p,15p,20)
</pre>
<p>Here, the circles use the FK5 units of degrees (except for the explicit use of pixels in the second radius), while the ellipse explicitly specifies pixels. The ellipse angle is in degrees.</p>
<p>Note that Chandra data format appears to use &quot;coordsys=physical&quot; implicitly. Therefore, for most Chandra applications, valid regions can be generated safely by asking ds9 to save/display regions in pixels using the PHYSICAL coordsys.</p> <h2>SEE ALSO</h2>
<p>See funtools(7) for a list of Funtools help pages</p>
