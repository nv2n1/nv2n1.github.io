---
title: "v.segment(1)"
name: "v-segment"
section: "1"
letter: "v"
url: "/docs/linux/man/1-v-segment/"
description: "v.segment – Creates points/segments from input vector lines and positions."
---

<p><i></i><b>v.segment</b> - Creates points/segments from input vector lines and positions.</p> <h2>KEYWORDS</h2>
<p>vector, geometry, node, point, segment, vertex</p> <h2>SYNOPSIS</h2>
<p>v.segment v.segment --help v.segment input=name [layer=string] output=name [rules=name] [--overwrite] [--help] [--verbose] [--quiet] [--ui]</p><h3>Flags:</h3><dl> 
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
<dt><b>input</b>=<i>name</i> <b>[required]</b></dt> 
<dd>Name of input vector lines map <br/> Or data source for direct OGR access</dd> 
<dt><b>layer</b>=<i>string</i></dt> 
<dd>Layer number or name <br/> Vector features can have category values in different layers. This number determines which layer to use. When used with direct OGR access this is the layer name. <br/> Default: <i>1</i></dd> 
<dt><b>output</b>=<i>name</i> <b>[required]</b></dt> 
<dd>Name for output vector map</dd> 
<dt><b>rules</b>=<i>name</i></dt> 
<dd>Name of file containing segment rules <br/> ’-’ for standard input</dd>
</dl><h2>DESCRIPTION</h2>
<p><i>v.segment</i> generates segments or points from input lines and from positions read from a text file or ’stdin’. It includes the creation of parallel lines or points in given destination from the line.</p>
<p>The format is: <br/>
</p>
<pre>P &lt;point id&gt;   &lt;line cat&gt; &lt;offset&gt; [&lt;side offset&gt;]
L &lt;segment id&gt; &lt;line cat&gt; &lt;start offset&gt; &lt;end offset&gt; [&lt;side offset&gt;]
</pre><p>The offsets can be percent values of the line length. If the offsets are negative, they start from the end node of the line. -0 means the end of the line.</p><p>The user could send to stdin something like: <br/>
</p>
<pre>P 1 356 24.56
P 2 495 12.31
P 3 500 -12.31
P 4 510 -20%
...
</pre><p>(pipe or redirect from file into the command).
</p><h2>NOTES</h2>
<p>A segment is only created for the first line found of the specified category.</p>
<p>Points are generated along the lines at the given distance(s) or percent(s) of the line length from the beginning or end, if offsets are negative, of the vector line.</p>
<p>The side offset is the orthogonal distance from the line. Positive side offsets are to the right side of the line going forward, negative offsets are to the left (<i>d.vect</i> with <i>display=shape,dir</i> shows the direction of vector lines). As the segment distance is measured along the original line, side-offset lines will be longer than the start-end segment distance for outside corners of curving lines, and shorter for inside corners.</p>
<p>All offsets are measured in map units (see &quot;<i>g.proj -p</i>&quot;) or percents of the line length, if followed by a % character.</p>
<p>To place a point in the middle of a line, 50% offset can be used or the <i>v.to.db</i> module may be used to find the line’s length. Then half of that distance can be used as the along-line offset.</p> <h2>EXAMPLES</h2>
<p>The examples are based on the North Carolina sample dataset.</p> <h3>Extraction of a line segment</h3>
<p>Extract line segment from 400m to 5000m from beginning of line 1: <br/>
</p>
<pre># extract lines from railroad map:
v.extract input=railroads output=myrr cats=1
# join segments into polyline and reassign category numbers
v.build.polylines myrr out=myrr_pol
v.category input=myrr_pol output=myrailroads option=add
# zoom to an area of interest
g.region vector=myrailroads -p
# show line, category, direction (to find the beginning)
d.mon wx0
d.vect map=myrailroads display=shape,cat,dir lsize=12
# extract line segment from 400m to 5000m from beginning of line 1
echo &quot;L 1 1 400 5000&quot; | v.segment input=myrailroads output=myrailroads_segl
d.erase
d.vect map=myrailroads
d.vect map=myrailroads_segl col=green width=2
# set node at 5000m from beginning of line 1
echo &quot;P 1 1 5000&quot; | v.segment input=myrailroads output=myrailroads_segp
d.vect map=myrailroads_segp icon=basic/circle color=red fcolor=red size=5
</pre><p>Extract line segment from 400m to 5000m from beginning of line 1</p> <h3>Parallel line segments</h3>
<p>Creation of parallel, 1km long line segments along the first 8km of track, offset 500m to the left of the tracks: <br/>
</p>
<pre>v.segment input=myrailroads output=myrailroads_segl_side &lt;&lt; EOF
L 1 1 1000 2000 -500
L 2 1 3000 4000 -500
L 3 1 5000 6000 -500
L 4 1 7000 8000 -500
EOF
d.erase
d.vect map=myrailroads display=shape,dir
d.vect -c map=myrailroads_segl_side width=2
</pre> <h3>Points equidistant along the tracks</h3>
<p>Creation of a series of points, spaced every 2km along the tracks: <br/>
</p>
<pre>v.segment input=myrailroads output=myrailroads_pt2km &lt;&lt; EOF
P 1 1 1000
P 2 1 3000
P 3 1 5000
P 4 1 7000
EOF
d.erase
d.vect map=myrailroads display=shape,dir
d.vect map=myrailroads_pt2km icon=basic/circle color=blue fcolor=blue size=5
</pre><p>A series of points, spaced every 2km along the tracks</p> <h3>Points equidistant along and offset the tracks</h3>
<p>Creation of a series of points, spaced every 2km along the tracks, offset 500m to the right: <br/>
</p>
<pre>v.segment input=myrailroads output=myrailroads_pt2kmO500m &lt;&lt; EOF
P 1 1 1000 500
P 2 1 3000 500
P 3 1 5000 500
P 4 1 7000 500
EOF
d.erase
d.vect map=myrailroads display=shape,dir
d.vect map=myrailroads_pt2kmO500m icon=basic/circle color=aqua fcolor=aqua size=5
</pre><p>A series of points, spaced every 2km along the tracks, offset 500m to the right</p> <h3>Points equidistant in percent along and offset the tracks</h3>
<p>Creation of a series of points, spaced every 10% of the line’s length along the tracks from the end of the line up to the middle point, offset 500m to the right: <br/>
</p>
<pre>v.segment input=myrailroads output=myrailroads_pt10pctO500m &lt;&lt; EOF
P 1 1  -0% 500
P 2 1 -10% 500
P 3 1 -20% 500
P 4 1 -30% 500
P 5 1 -40% 500
P 6 1 -50% 500
EOF
d.erase
d.vect map=myrailroads display=shape,dir
d.vect map=myrailroads_pt10pctO500m icon=basic/circle color=red fcolor=black size=5
</pre><p>A series of points, spaced every 10% of the line’s length along the tracks from the end of the line up to the middle point, offset 500m to the right</p> <h2>KNOWN ISSUES</h2>
<p>There is a problem with side-offset parallel line generation for inside corners.</p> <h2>SEE ALSO</h2>
<p><i></i> <i>LRS tutorial (Linear Referencing System),</i> <br/> d.vect, v.build.polylines, v.lrs.segment, v.parallel, v.split, v.to.db, v.to.points </p> <h2>AUTHOR</h2>
<p>Radim Blazek, ITC-Irst, Trento, Italy</p> <h2>SOURCE CODE</h2>
<p>Available at: v.segment source code (history)</p>
<p>Latest change: Thursday Sep 25 10:12:29 2025 in commit: 0833f2b40bea56ce019bc509f9feb4a9a3dc9f03</p>
<p>Main index | Vector index | Topics index | Keywords index | Graphical index | Full index</p>
<p>© 2003-2026 GRASS Development Team, GRASS 8.5.0 Reference Manual</p>
