---
title: "d.where(1)"
name: "d-where"
section: "1"
letter: "d"
url: "/docs/linux/man/1-d-where/"
description: "d.where – Identifies the geographic coordinates associated with point locations given in display coordinates."
---

<p><i></i><b>d.where</b> - Identifies the geographic coordinates associated with point locations given in display coordinates.</p> <h2>KEYWORDS</h2>
<p>display, sampling, position, querying</p> <h2>SYNOPSIS</h2>
<p>d.where d.where --help d.where [-dlwf] [at=x,y[,x,y,...]] [input=name] [--help] [--verbose] [--quiet] [--ui]</p><h3>Flags:</h3><dl> 
<dt><b>-d</b></dt> 
<dd>Output lat/long in decimal degree</dd> 
<dt><b>-l</b></dt> 
<dd>Output lat/long referenced to current ellipsoid</dd> 
<dt><b>-w</b></dt> 
<dd>Output lat/long referenced to WGS84 ellipsoid using datum transformation parameters defined in current location (if available)</dd> 
<dt><b>-f</b></dt> 
<dd>Output frame coordinates of current display monitor (percentage)</dd> 
<dt><b>--help</b></dt> 
<dd>Print usage summary</dd> 
<dt><b>--verbose</b></dt> 
<dd>Verbose module output</dd> 
<dt><b>--quiet</b></dt> 
<dd>Quiet module output</dd> 
<dt><b>--ui</b></dt> 
<dd>Force launching GUI dialog</dd>
</dl><h3>Parameters:</h3><dl> 
<dt><b>at</b>=<i>x,y[,</i><i>x,y</i>,...]</dt> 
<dd>Display coordinates to convert</dd> 
<dt><b>input</b>=<i>name</i></dt> 
<dd>File from which to read coordinates (&quot;-&quot; to read from stdin)</dd>
</dl><h2>DESCRIPTION</h2>
<p><i>d.where</i> is an <i>interactive</i> program that allows the user, using the pointing device (mouse), to identify the geographic coordinates associated with point locations within the current geographic region in the active display frame on the graphics monitor.</p>
<p>Each mouse click will output the easting and northing of the point currently located beneath the mouse pointer. A mouse-button menu is presented so the user knows which mouse buttons to use. The output is always printed to the terminal screen; if the output is redirected into a file, it will be written to the file as well.</p>
<p>Mouse buttons: <br/>
</p>
<pre>     Left:   where am i
     Middle: draw to/from here
     Right:  quit this
</pre><p>The left mouse button prints the coordinates at the selected point, the middle mouse button allows you to query two points (they are connected by a line for convenience). Use the right mouse button to exit the module.</p><h2>NOTES</h2>
<p>This program uses the current geographic region setting and active frame. It is not necessary, although useful, to have displayed a map in the current frame before running <i>d.where</i>. The <b>-d</b> flag allows the user to optionally output latitude/longitude coordinates pair(s) in decimal degree rather than DD:MM:SS format. The <b>-w</b> flag is only valid if a datum is defined for the current project’s coordinate reference system. If the <b>-f</b> flag is given the x,y frame coordinates of the active display monitor will be returned (as a percentage, 0,0 is bottom left).</p> <h2>EXAMPLE</h2>
<p>Query position in map (North Carolina sample dataset): <br/>
</p>
<pre>d.rast elevation
d.where
</pre> <h2>SEE ALSO</h2>
<p><i></i> <i>d.what.rast,</i> <i>d.what.vect,</i> <i>g.region,</i> <i>v.what.rast,</i> <i>v.what.vect</i> <i></i></p> <h2>AUTHORS</h2>
<p>James Westervelt, <br/> Michael Shapiro, <br/> U.S. Army Construction Engineering Research Laboratory</p> <h2>SOURCE CODE</h2>
<p>Available at: d.where source code (history)</p>
<p>Latest change: Monday Dec 08 21:47:55 2025 in commit: d3c6479bef77a58e3b5d85259303dbfb9c1babe8</p>
<p>Main index | Display index | Topics index | Keywords index | Graphical index | Full index</p>
<p>© 2003-2026 GRASS Development Team, GRASS 8.5.0 Reference Manual</p>
