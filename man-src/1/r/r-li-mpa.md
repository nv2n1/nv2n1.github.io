---
title: "r.li.mpa(1)"
name: "r-li-mpa"
section: "1"
letter: "r"
url: "/docs/linux/man/1-r-li-mpa/"
description: "r.li.mpa – Calculates mean pixel attribute index on a raster map"
---

<p><i></i><b>r.li.mpa</b> - Calculates mean pixel attribute index on a raster map</p> <h2>KEYWORDS</h2>
<p>raster, landscape structure analysis, patch index</p> <h2>SYNOPSIS</h2>
<p>r.li.mpa r.li.mpa --help r.li.mpa input=name config=name output=name [--overwrite] [--help] [--verbose] [--quiet] [--ui]</p><h3>Flags:</h3><dl> 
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
<p><i>r.li.mpa</i> (mean pixel attribute) calculates the average value of the attribute of all the non-null cells in the sampling area as: <br/> with: <br/>
</p> <ul> <li><b>i</b>: attribute</li> <li><b>m</b>: number of non-null attributes in the sampling area</li> <li><b>wi</b>: number of cells of attribute i</li> <li><b>size</b>: size of sampling area (in cells)</li>
</ul> <h2>NOTES</h2>
<p>Do not use absolute path names for the <b>config</b> and <b>output</b> file/map parameters. If the &quot;moving window&quot; method was selected in <b>g.gui.rlisetup</b>, then the output will be a raster map, otherwise an ASCII file will be generated in the folder C:\Users\userxy\AppData\Roaming\GRASS8\r.li\output\ (MS-Windows) or $HOME/.grass8/r.li/output/ (GNU/Linux).</p>
<p>If the input raster map contains only NULL values then <i>r.li.mpa</i> considers to have 0 patches. <br/> If area is 0 <i>r.li.mpa</i> returns -1; it is possible only if the raster is masked <br/> If you want to change these -1 values to NULL, run subsequently on the resulting map: <br/>
</p>
<pre>r.null setnull=-1 input=my_map
</pre><p>after index calculation.</p><h2>EXAMPLES</h2>
<p>To calculate the mean pixel attribute index on map <i>my_map</i>, using <i>my_conf</i> configuration file (previously defined with <i>g.gui.rlisetup</i>) and saving results in <i>my_out</i>, run: <br/>
</p>
<pre>r.li.mpa input=my_map conf=my_conf output=my_out
</pre>
<p>Forest map (Spearfish sample dataset) example: <br/>
</p>
<pre>g.region raster=landcover.30m -p
r.mapcalc &quot;forests = if(landcover.30m &gt;= 41 &amp;&amp; landcover.30m &lt;= 43,1,null())&quot;
r.li.mpa input=forests conf=movwindow7 out=forests_mpa_mov7
r.univar forests_mpa_mov7
</pre>
<p>Forest map (North Carolina sample dataset) example: <br/>
</p>
<pre>g.region raster=landclass96 -p
r.mapcalc &quot;forests = if(landclass96 == 5, 1, null() )&quot;
r.li.mpa input=forests conf=movwindow7 out=forests_mpa_mov7
# verify
r.univar forests_mpa_mov7
r.to.vect input=forests output=forests type=area
d.mon wx0
d.rast forests_mpa_mov7
d.vect forests type=boundary
</pre> <h2>SEE ALSO</h2>
<p><i></i> <i>r.li (package overview),</i> <i>g.gui.rlisetup</i> <i></i></p> <h2>REFERENCES</h2>
<p>McGarigal, K., and B. J. Marks. 1995. FRAGSTATS: spatial pattern analysis program for quantifying landscape structure. USDA For. Serv. Gen. Tech. Rep. PNW-351. (PDF)</p> <h2>AUTHORS</h2>
<p>Serena Pallecchi, student of Computer Science University of Pisa (Italy). <br/> Commission from Faunalia Pontedera (PI), Italy (www.faunalia.it) <br/> Markus Metz</p> <h2>SOURCE CODE</h2>
<p>Available at: r.li.mpa source code (history)</p>
<p>Latest change: Friday Apr 17 01:04:26 2026 in commit: 32a143358df26b2e518b03c7e0d79541e8d1e5b1</p>
<p>Main index | Raster index | Topics index | Keywords index | Graphical index | Full index</p>
<p>© 2003-2026 GRASS Development Team, GRASS 8.5.0 Reference Manual</p>
