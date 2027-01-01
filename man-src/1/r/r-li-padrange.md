---
title: "r.li.padrange(1)"
name: "r-li-padrange"
section: "1"
letter: "r"
url: "/docs/linux/man/1-r-li-padrange/"
description: "r.li.padrange – Calculates range of patch area size on a raster map"
---

<p><i></i><b>r.li.padrange</b> - Calculates range of patch area size on a raster map</p> <h2>KEYWORDS</h2>
<p>raster, landscape structure analysis, patch index</p> <h2>SYNOPSIS</h2>
<p>r.li.padrange r.li.padrange --help r.li.padrange input=name config=name output=name [--overwrite] [--help] [--verbose] [--quiet] [--ui]</p><h3>Flags:</h3><dl> 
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
<dd>Name of input raster map</dd> 
<dt><b>config</b>=<i>name</i> <b>[required]</b></dt> 
<dd>Configuration file</dd> 
<dt><b>output</b>=<i>name</i> <b>[required]</b></dt> 
<dd>Name for output raster map</dd>
</dl><h2>DESCRIPTION</h2>
<p><i>r.li.padrange</i> calculates the range of patch area sizes in hectares as: <br/> with: <br/>
</p> <ul> <li><b>amax</b>: max patch area size</li> <li><b>amin</b>: min patch area size</li>
</ul> <p>This index is calculated using a 4 neighbour algorithm, diagonal cells are ignored when tracing a patch.</p> <h2>NOTES</h2>
<p>Do not use absolute path names for the <b>config</b> and <b>output</b> file/map parameters. If the &quot;moving window&quot; method was selected in <b>g.gui.rlisetup</b>, then the output will be a raster map, otherwise an ASCII file will be generated in the folder C:\Users\userxy\AppData\Roaming\GRASS8\r.li\output\ (MS-Windows) or $HOME/.grass8/r.li/output/ (GNU/Linux).</p>
<p>If the sample area contains only NULL values then <i>r.li.padrange</i> returns NULL. <br/>
</p> <h2>EXAMPLES</h2>
<p>To calculate range of patch area size index on map <i>my_map</i>, using <i>my_conf</i> configuration file (previously defined with <i>g.gui.rlisetup</i>) and saving results in <i>my_out</i>, run: <br/>
</p>
<pre>r.li.padrange input=my_map conf=my_conf output=my_out
</pre>
<p>Forest map (Spearfish sample dataset) example: <br/>
</p>
<pre>g.region raster=landcover.30m -p
r.mapcalc &quot;forests = if(landcover.30m &gt;= 41 &amp;&amp; landcover.30m &lt;= 43,1,null())&quot;
r.li.padrange input=forests conf=movwindow7 out=forests_padrange_mov7
r.univar forests_padrange_mov7
</pre>
<p>Forest map (North Carolina sample dataset) example: <br/>
</p>
<pre>g.region raster=landclass96 -p
r.mapcalc &quot;forests = if(landclass96 == 5, 1, null() )&quot;
r.li.padrange input=forests conf=movwindow7 out=forests_padrange_mov7
# verify
r.univar forests_padrange_mov7
r.to.vect input=forests output=forests type=area
d.mon wx0
d.rast forests_padrange_mov7
d.vect forests type=boundary
</pre> <h2>SEE ALSO</h2>
<p><i></i> <i>r.li (package overview),</i> <i>g.gui.rlisetup</i> <i></i></p> <h2>REFERENCES</h2>
<p>McGarigal, K., and B. J. Marks. 1995. FRAGSTATS: spatial pattern analysis program for quantifying landscape structure. USDA For. Serv. Gen. Tech. Rep. PNW-351. (PDF)</p> <h2>AUTHORS</h2>
<p>Michael Shapiro - CERL (patch identification) <br/> Markus Metz (statistics)</p> <h2>SOURCE CODE</h2>
<p>Available at: r.li.padrange source code (history)</p>
<p>Latest change: Friday Apr 17 01:04:26 2026 in commit: 32a143358df26b2e518b03c7e0d79541e8d1e5b1</p>
<p>Main index | Raster index | Topics index | Keywords index | Graphical index | Full index</p>
<p>© 2003-2026 GRASS Development Team, GRASS 8.5.0 Reference Manual</p>
