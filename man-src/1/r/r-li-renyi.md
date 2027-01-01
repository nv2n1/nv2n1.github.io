---
title: "r.li.renyi(1)"
name: "r-li-renyi"
section: "1"
letter: "r"
url: "/docs/linux/man/1-r-li-renyi/"
description: "r.li.renyi – Calculates Renyi’s diversity index on a raster map"
---

<p><i></i><b>r.li.renyi</b> - Calculates Renyi’s diversity index on a raster map</p> <h2>KEYWORDS</h2>
<p>raster, landscape structure analysis, diversity index</p> <h2>SYNOPSIS</h2>
<p>r.li.renyi r.li.renyi --help r.li.renyi input=name config=name alpha=string output=name [--overwrite] [--help] [--verbose] [--quiet] [--ui]</p><h3>Flags:</h3><dl> 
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
<dt><b>alpha</b>=<i>string</i> <b>[required]</b></dt> 
<dd>Alpha value is the order of the generalized entropy</dd> 
<dt><b>output</b>=<i>name</i> <b>[required]</b></dt> 
<dd>Name for output raster map</dd>
</dl><h2>DESCRIPTION</h2>
<p><i>r.li.renyi</i> calculates the &quot;Renyi’s diversity index&quot; as: <br/> with:</p> <ul> <li><b>H</b>: Renyi entropy</li> <li><b>alpha</b>: order of the generalized entropy</li> <li><b>i</b>: patch type</li> <li><b>S</b>: number of different patch types</li> <li><b>pi</b>: proportional abundance of patch type <i>i</i></li>
</ul> <h2>NOTES</h2>
<p>Do not use absolute path names for the <b>config</b> and <b>output</b> file/map parameters. If the &quot;moving window&quot; method was selected in <b>g.gui.rlisetup</b>, then the output will be a raster map, otherwise an ASCII file will be generated in the folder C:\Users\userxy\AppData\Roaming\GRASS8\r.li\output\ (MS-Windows) or $HOME/.grass8/r.li/output/ (GNU/Linux).</p>
<p>If the input raster map contains only NULL values then <i>r.li.renyi</i> returns NULL.</p> <h2>EXAMPLES</h2>
<p>To calculate Renyi’s diversity index on map <i>my_map</i>, using <i>my_conf</i> configuration file (previously defined with <i>g.gui.rlisetup</i>) and saving results in <i>my_out</i>, run: <br/>
</p>
<pre>r.li.renyi input=my_map conf=my_conf output=my_out alpha=0.6
</pre>
<p>Forest map (Spearfish sample dataset) example: <br/>
</p>
<pre>g.region raster=landcover.30m -p
r.mapcalc &quot;forests = if(landcover.30m &gt;= 41 &amp;&amp; landcover.30m &lt;= 43,1,null())&quot;
r.li.renyi input=forests conf=movwindow7 out=forests_renyi_mov7_a06 alpha=0.6
r.univar forests_renyi_mov7_a06
</pre>
<p>Forest map (North Carolina sample dataset) example: <br/>
</p>
<pre>g.region raster=landclass96 -p
r.mapcalc &quot;forests = if(landclass96 == 5, 1, null() )&quot;
r.li.renyi input=forests conf=movwindow7 out=forests_renyi_mov7
# verify
r.univar forests_renyi_mov7
r.to.vect input=forests output=forests type=area
d.mon wx0
d.rast forests_renyi_mov7
d.vect forests type=boundary
</pre> <h2>SEE ALSO</h2>
<p><i></i> <i>r.li (package overview),</i> <i>g.gui.rlisetup</i> <i></i></p> <h2>REFERENCES</h2>
<p>McGarigal, K., and B. J. Marks. 1995. FRAGSTATS: spatial pattern analysis program for quantifying landscape structure. USDA For. Serv. Gen. Tech. Rep. PNW-351. (PDF)</p> <h2>AUTHORS</h2>
<p>Luca Delucchi and Duccio Rocchini, Fondazione E. Mach (Italy), based on the <i>r.li.shannon</i> code developed by Serena Pallecchi, student of Computer Science University of Pisa (Italy).</p> <h2>SOURCE CODE</h2>
<p>Available at: r.li.renyi source code (history)</p>
<p>Latest change: Tuesday Apr 29 06:19:47 2025 in commit: 12f893be22c8aeda9b048070dde6a4a230791e2a</p>
<p>Main index | Raster index | Topics index | Keywords index | Graphical index | Full index</p>
<p>© 2003-2026 GRASS Development Team, GRASS 8.5.0 Reference Manual</p>
