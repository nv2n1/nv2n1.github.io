---
title: "d.geodesic(1)"
name: "d-geodesic"
section: "1"
letter: "d"
url: "/docs/linux/man/1-d-geodesic/"
description: "d.geodesic – Displays a geodesic line, tracing the shortest distance between two geographic points along a great circle, in a longitude/latitude data set."
---

<p><i></i><b>d.geodesic</b> - Displays a geodesic line, tracing the shortest distance between two geographic points along a great circle, in a longitude/latitude data set.</p> <h2>KEYWORDS</h2>
<p>display, distance, great circle, shortest path</p> <h2>SYNOPSIS</h2>
<p>d.geodesic d.geodesic --help d.geodesic coordinates=lon1,lat1,lon2,lat2 [line_color=name] [text_color=name] [units=string] [--help] [--verbose] [--quiet] [--ui]</p><h3>Flags:</h3><dl> 
<dt><b>--help</b></dt> 
<dd>Print usage summary</dd> 
<dt><b>--verbose</b></dt> 
<dd>Verbose module output</dd> 
<dt><b>--quiet</b></dt> 
<dd>Quiet module output</dd> 
<dt><b>--ui</b></dt> 
<dd>Force launching GUI dialog</dd>
</dl><h3>Parameters:</h3><dl> 
<dt><b>coordinates</b>=<i>lon1,lat1,lon2,lat2</i> <b>[required]</b></dt> 
<dd>Starting and ending coordinates</dd> 
<dt><b>line_color</b>=<i>name</i></dt> 
<dd>Line color <br/> Either a standard color name or R:G:B triplet <br/> Default: <i>black</i></dd> 
<dt><b>text_color</b>=<i>name</i></dt> 
<dd>Text color <br/> Either a standard color name or R:G:B triplet</dd> 
<dt><b>units</b>=<i>string</i></dt> 
<dd>Units <br/> Units <br/> Options: <i>meters, kilometers, feet, miles</i> <br/> Default: <i>meters</i></dd>
</dl><h2>DESCRIPTION</h2>
<p><i>d.geodesic</i> displays a geodesic line in the active frame on the user’s graphics monitor. This is also known as the great circle line and traces the shortest distance between two user-specified points on the curved surface of a longitude/latitude data set. The two coordinate locations named must fall within the boundaries of the user’s current geographic region.</p> <h2>OPTIONS</h2>
<p>By default black line color and red text color will be used.</p>
<p>By indicating the starting and ending coordinates of the geodesic, the line and its length (by default in meters) are displayed to the graphical output. If the text color is set to <i>none</i>, the great circle distance is not displayed.</p> <h2>EXAMPLE</h2>
<p>A geodesic line if shown over the political map of the world (demolocation dataset): <br/>
</p>
<pre>g.region vector=country_boundaries -p
d.mon wx0
d.vect country_boundaries type=area
# show additionally a 20 degree grid
d.grid 20
d.geodesic coordinates=55:58W,33:18S,26:43E,60:37N \
  line_color=yellow text_color=red units=kilometers
</pre>
<p><i>Geodesic line (great circle line)</i></p> <h2>NOTES</h2>
<p>This program works only with longitude/latitude coordinate system.</p> <h2>SEE ALSO</h2>
<p><i></i> <i>d.rhumbline,</i> <i>d.grid,</i> <i>m.measure</i> <i></i></p> <h2>AUTHOR</h2>
<p>Michael Shapiro, U.S. Army Construction Engineering Research Laboratory</p> <h2>SOURCE CODE</h2>
<p>Available at: d.geodesic source code (history)</p>
<p>Latest change: Thursday May 08 14:17:52 2025 in commit: 3caa352f78f86a51ca463a6f1ba7ffe3db9771df</p>
<p>Main index | Display index | Topics index | Keywords index | Graphical index | Full index</p>
<p>© 2003-2026 GRASS Development Team, GRASS 8.5.0 Reference Manual</p>
