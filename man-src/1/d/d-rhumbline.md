---
title: "d.rhumbline(1)"
name: "d-rhumbline"
section: "1"
letter: "d"
url: "/docs/linux/man/1-d-rhumbline/"
description: "d.rhumbline – Displays the rhumbline joining two longitude/latitude coordinates."
---

<p><i></i><b>d.rhumbline</b> - Displays the rhumbline joining two longitude/latitude coordinates.</p> <h2>KEYWORDS</h2>
<p>display, distance, rhumbline</p> <h2>SYNOPSIS</h2>
<p>d.rhumbline d.rhumbline --help d.rhumbline coordinates=lon1,lat1,lon2,lat2 [line_color=name] [--help] [--verbose] [--quiet] [--ui]</p><h3>Flags:</h3><dl> 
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
</dl><h2>DESCRIPTION</h2>
<p>A rhumbline (loxodrome) is a line following a constant angle of the compass (i.e., a line of constant direction). It crosses all meridians at the same angle, i.e. a path of constant bearing. <i>d.rhumbline</i> displays the rhumbline joining any two user-specified points in the active frame on the user’s graphics monitor. The named coordinate locations must fall within the boundaries of the user’s current geographic region.</p>
<p>The user has to specify the starting and ending longitude/latitude coordinates of the rhumbline and (optionally) the color in which the rhumbline will be displayed; in this case, the program will run non-interactively.</p> <h2>EXAMPLE</h2>
<p>A geodesic line if shown over the political map of the world (demolocation dataset): <br/>
</p>
<pre>g.region vector=country_boundaries -p
d.mon wx0
d.vect country_boundaries type=area
d.rhumbline coordinates=55:58W,33:18S,26:43E,60:37N \
  line_color=yellow
# show additionally 10 degree grid
d.grid 10
</pre>
<p><i>Rhumbline (loxodrome)</i></p> <h2>NOTES</h2>
<p>This program works only with longitude/latitude coordinate system.</p> <h2>SEE ALSO</h2>
<p><i></i> <i>d.geodesic,</i> <i>d.grid,</i> <i>m.measure</i> <i></i></p> <h2>AUTHOR</h2>
<p>Michael Shapiro, U.S. Army Construction Engineering Research Laboratory</p> <h2>SOURCE CODE</h2>
<p>Available at: d.rhumbline source code (history)</p>
<p>Latest change: Friday Apr 17 01:04:26 2026 in commit: 32a143358df26b2e518b03c7e0d79541e8d1e5b1</p>
<p>Main index | Display index | Topics index | Keywords index | Graphical index | Full index</p>
<p>© 2003-2026 GRASS Development Team, GRASS 8.5.0 Reference Manual</p>
