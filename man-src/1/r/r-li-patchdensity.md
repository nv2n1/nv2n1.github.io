---
title: "r.li.patchdensity(1)"
name: "r-li-patchdensity"
section: "1"
letter: "r"
url: "/docs/linux/man/1-r-li-patchdensity/"
description: "r.li.patchdensity – Calculates patch density index on a raster map, using a 4 neighbour algorithm"
---

<p><i></i><b>r.li.patchdensity</b> - Calculates patch density index on a raster map, using a 4 neighbour algorithm</p> <h2>KEYWORDS</h2>
<p>raster, landscape structure analysis, patch index</p> <h2>SYNOPSIS</h2>
<p>r.li.patchdensity r.li.patchdensity --help r.li.patchdensity input=name config=name output=name [--overwrite] [--help] [--verbose] [--quiet] [--ui]</p><h3>Flags:</h3><dl> 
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
<p><i>r.li.patchdensity</i> calculates the &quot;patch density index&quot;, the number of patches per square kilometer, as: <br/>
</p>
<pre>PD = Npatch / A
</pre>
<p>with:</p> <ul> <li><b>A</b>:sampling area size</li> <li><b>Npatch</b>: number of patches</li>
</ul> <p>This index is calculated using a 4 neighbour algorithm, diagonal cells are ignored when tracing a patch.</p> <h2>NOTES</h2>
<p>Do not use absolute path names for the <b>config</b> and <b>output</b> file/map parameters. If the &quot;moving window&quot; method was selected in <b>g.gui.rlisetup</b>, then the output will be a raster map, otherwise an ASCII file will be generated in the folder C:\Users\userxy\AppData\Roaming\GRASS8\r.li\output\ (MS-Windows) or $HOME/.grass8/r.li/output/ (GNU/Linux).</p>
<p>A sample area of only NULL values is considered to have zero patches, that is, the result is always ≥ 0.</p> <h2>EXAMPLES</h2>
<p>To calculate patch density index on map <i>my_map</i>, using <i>my_conf</i> configuration file (previously defined with <i>g.gui.rlisetup</i>) and saving results in <i>my_out</i>, run: <br/>
</p>
<pre>r.li.patchdensity input=my_map conf=my_conf output=my_out
</pre>
<p>Example for Spearfish forest areas: <br/>
</p>
<pre>g.region raster=landcover.30m -p
# extract forested areas:
r.category landcover.30m
r.mapcalc &quot;forests = if(landcover.30m &gt;= 41 &amp;&amp; landcover.30m &lt;= 43, 1, null())&quot;
# patch density (7x7 moving window defined in g.gui.rlisetup):
r.li.patchdensity forests conf=movwindow7 out=forests_p_dens7
r.univar forests_p_dens7
d.rast.leg forests_p_dens7
r.to.vect forests out=forests feature=area
d.vect forests type=boundary
</pre>
<p>Forest map (North Carolina sample dataset) example: <br/>
</p>
<pre>g.region raster=landclass96 -p
r.mapcalc &quot;forests = if(landclass96 == 5, 1, null() )&quot;
r.li.patchdensity input=forests conf=movwindow7 out=forests_patchdensity_mov7
# verify
r.univar forests_patchdensity_mov7
r.to.vect input=forests output=forests type=area
d.mon wx0
d.rast forests_patchdensity_mov7
d.vect forests type=boundary
</pre> <h2>SEE ALSO</h2>
<p><i></i> <i>r.li (package overview),</i> <i>g.gui.rlisetup</i> <i></i></p> <h2>REFERENCES</h2>
<p>McGarigal, K., and B. J. Marks. 1995. FRAGSTATS: spatial pattern analysis program for quantifying landscape structure. USDA For. Serv. Gen. Tech. Rep. PNW-351. (PDF)</p> <h2>AUTHORS</h2>
<p>Michael Shapiro - CERL (patch identification) <br/> Markus Metz (statistics)</p> <h2>SOURCE CODE</h2>
<p>Available at: r.li.patchdensity source code (history)</p>
<p>Latest change: Friday Apr 17 01:04:26 2026 in commit: 32a143358df26b2e518b03c7e0d79541e8d1e5b1</p>
<p>Main index | Raster index | Topics index | Keywords index | Graphical index | Full index</p>
<p>© 2003-2026 GRASS Development Team, GRASS 8.5.0 Reference Manual</p>
