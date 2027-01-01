---
title: "v.lrs.segment(1)"
name: "v-lrs-segment"
section: "1"
letter: "v"
url: "/docs/linux/man/1-v-lrs-segment/"
description: "v.lrs.segment – Creates points/segments from input lines, linear reference system and positions read from stdin or a file."
---

<p><i></i><b>v.lrs.segment</b> - Creates points/segments from input lines, linear reference system and positions read from stdin or a file.</p> <h2>KEYWORDS</h2>
<p>vector, linear reference system, network</p> <h2>SYNOPSIS</h2>
<p>v.lrs.segment v.lrs.segment --help v.lrs.segment input=name output=name [llayer=string] [rsdriver=string] [rsdatabase=string] rstable=string [file=name] [--overwrite] [--help] [--verbose] [--quiet] [--ui]</p><h3>Flags:</h3><dl> 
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
<dd>Name of input vector map <br/> Input vector map containing lines</dd> 
<dt><b>output</b>=<i>name</i> <b>[required]</b></dt> 
<dd>Output vector map where segments will be written</dd> 
<dt><b>llayer</b>=<i>string</i></dt> 
<dd>Layer number or name <br/> Line layer <br/> Default: <i>1</i></dd> 
<dt><b>rsdriver</b>=<i>string</i></dt> 
<dd>Driver name for reference system table <br/> Options: <i>dbf, mysql, odbc, ogr, pg, sqlite</i> <br/> Default: <i>sqlite</i></dd> 
<dt><b>rsdatabase</b>=<i>string</i></dt> 
<dd>Database name for reference system table <br/> Default: <i>$GISDBASE/$LOCATION_NAME/$MAPSET/sqlite/sqlite.db</i></dd> 
<dt><b>rstable</b>=<i>string</i> <b>[required]</b></dt> 
<dd>Name of the reference system table</dd> 
<dt><b>file</b>=<i>name</i></dt> 
<dd>Name of file containing segment rules. If not given, read from stdin.</dd>
</dl><h2>DESCRIPTION</h2>
<p><i>v.lrs.segment</i> creates points/segments from input lines, linear reference system and positions read from standard in or a file.</p>
<p>The format is as follows: <br/>
</p>
<pre>P &lt;point_id&gt; &lt;line_id&gt; &lt;milepost&gt;+&lt;offset&gt; [&lt;side offset&gt;]
L &lt;segment_id&gt; &lt;line_id&gt; &lt;milepost&gt;+&lt;offset&gt; &lt;milepost&gt;+&lt;offset&gt; [&lt;side offset&gt;]
</pre> <h2>NOTES</h2>
<p>For more information and examples see the help page for <i>v.lrs.segment</i>’s sister module, <i>v.segment</i>.</p> <h2>EXAMPLE</h2>
<p>This example is written for the Spearfish dataset (it continues the example from <i>v.lrs.create</i>).</p>
<p>In this example, the ’route_lrs’ shall be extended for a new position (point) along the LRS after bus stop 4: <br/>
</p>
<pre># new point on LRS
echo &quot;P 7 22 4+180&quot; | v.lrs.segment route_lrs out=route_lrs_new rstable=route_lrs
g.region vector=route_lrs n=n+100 s=s-100 -p
d.erase
# existing LRS
d.vect route_lrs
d.vect busstops disp=attr attr=cat size=10 bg=white lcol=blue yref=bottom
d.vect busstops icon=basic/circle fcol=blue
db.select table=route_lrs
# show modified map
d.vect route_lrs_new col=red
</pre> <h2>TODO</h2>
<p>Figure out how to merge result into existing LRS map and table.</p> <h2>SEE ALSO</h2>
<p><i></i> <i>v.lrs.create,</i> <i>v.lrs.where,</i> <i>v.lrs.label,</i> <i>v.segment</i> <i></i></p>
<p><i></i> <i>LRS tutorial,</i> <br/> Introducing the Linear Reference System in GRASS </p> <h2>AUTHOR</h2>
<p>Radim Blazek</p> <h2>SOURCE CODE</h2>
<p>Available at: v.lrs.segment source code (history)</p>
<p>Latest change: Wednesday Jul 02 11:14:35 2025 in commit: 99682b0ce35a99593a2f048c9200fd21f735b2ff</p>
<p>Main index | Vector index | Topics index | Keywords index | Graphical index | Full index</p>
<p>© 2003-2026 GRASS Development Team, GRASS 8.5.0 Reference Manual</p>
