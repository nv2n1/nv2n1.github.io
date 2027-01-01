---
title: "r.li.edgedensity(1)"
name: "r-li-edgedensity"
section: "1"
letter: "r"
url: "/docs/linux/man/1-r-li-edgedensity/"
description: "r.li.edgedensity – Calculates edge density index on a raster map, using a 4 neighbour algorithm"
---

<p><i></i><b>r.li.edgedensity</b> - Calculates edge density index on a raster map, using a 4 neighbour algorithm</p> <h2>KEYWORDS</h2>
<p>raster, landscape structure analysis, patch index</p> <h2>SYNOPSIS</h2>
<p>r.li.edgedensity r.li.edgedensity --help r.li.edgedensity [-b] input=name config=name output=name [patch_type=string] [--overwrite] [--help] [--verbose] [--quiet] [--ui]</p><h3>Flags:</h3><dl> 
<dt><b>-b</b></dt> 
<dd>Exclude border edges</dd> 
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
<dt><b>patch_type</b>=<i>string</i></dt> 
<dd>The value of the patch type <br/> It can be integer, double or float; it will be changed in function of map type</dd>
</dl><h2>DESCRIPTION</h2>
<p><i>r.li.edgedensity </i>calculates:</p> <ul> <li>the density of all edges of patch type <i>k</i> , or</li> <li>the density of all edges in the sampling area if <i>k</i> is not specified,</li>
</ul> <p>with:</p> <ul> <li><b>k</b>: patch type</li> <li><b>m</b>: number of patch types</li> <li><b>n</b>: number of edge segments of patch type k</li> <li><b>eik </b>:total edge length in the landscape involving patch type k</li> <li><b>Area</b>: total landscape area</li>
</ul> <p>The unit is meters per hectare.</p> <h2>NOTES</h2>
<p>Do not use absolute path names for the <b>config</b> and <b>output</b> file/map parameters. If the &quot;moving window&quot; method was selected in <b>g.gui.rlisetup</b>, then the output will be a raster map, otherwise an ASCII file will be generated in the folder C:\Users\userxy\AppData\Roaming\GRASS8\r.li\output\ (MS-Windows) or $HOME/.grass8/r.li/output/ (GNU/Linux).</p>
<p>If the input raster map contains only NULL values then <i>r.li.edgedensity</i> consider to have 0 patches. <br/> If area is 0 <i>r.li.edgedensity</i> returns NULL; this is only possible if input raster is masked.</p> <h2>EXAMPLES</h2>
<p>To calculate the edge density index on map <i>my_map</i>, using <i>my_conf</i> configuration file (previously defined with <i>g.gui.rlisetup</i>) and saving results in <i>my_out</i>, run: <br/>
</p>
<pre>r.li.edgedensity input=my_map conf=my_conf output=my_out
</pre>
<p>To calculate edge density index of patch_type 34, using &quot;my_conf&quot; configuration file and on map &quot;my_map&quot;, saving results in &quot;my_out&quot; file run: <br/>
</p>
<pre>r.li.edgedensity input=my_map conf=my_conf output=my_out patch_type=34
</pre>
<p>Forest map (Spearfish sample dataset) example: <br/>
</p>
<pre>g.region raster=landcover.30m -p
r.mapcalc &quot;forests = if(landcover.30m &gt;= 41 &amp;&amp; landcover.30m &lt;= 43,1,null())&quot;
r.li.edgedensity input=forests conf=movwindow7 out=forests_edgedens_mov7
r.univar forests_edgedens_mov7
</pre>
<p>Forest map (North Carolina sample dataset) example: <br/>
</p>
<pre>g.region raster=landclass96 -p
r.mapcalc &quot;forests = if(landclass96 == 5, 1, null() )&quot;
r.li.edgedensity input=forests conf=movwindow7 out=forests_edgedensity_mov7
# verify
r.univar forests_edgedensity_mov7
r.to.vect input=forests output=forests type=area
d.mon wx0
d.rast forests_edgedensity_mov7
d.vect forests type=boundary
</pre> <h2>SEE ALSO</h2>
<p><i></i> <i>r.li (package overview),</i> <i>g.gui.rlisetup</i> <i></i></p> <h2>REFERENCES</h2>
<p>McGarigal, K., and B. J. Marks. 1995. FRAGSTATS: spatial pattern analysis program for quantifying landscape structure. USDA For. Serv. Gen. Tech. Rep. PNW-351. (PDF)</p> <h2>AUTHORS</h2>
<p>Serena Pallecchi, student of Computer Science University of Pisa (Italy). <br/> Commission from Faunalia Pontedera (PI), Italy (www.faunalia.it) <br/> Markus Metz</p> <h2>SOURCE CODE</h2>
<p>Available at: r.li.edgedensity source code (history)</p>
<p>Latest change: Wednesday Apr 30 17:57:46 2025 in commit: 633b0261cc1d660aa1be383297c3ad1be98f03cd</p>
<p>Main index | Raster index | Topics index | Keywords index | Graphical index | Full index</p>
<p>© 2003-2026 GRASS Development Team, GRASS 8.5.0 Reference Manual</p>
