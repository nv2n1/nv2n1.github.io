---
title: "r.li.cwed(1)"
name: "r-li-cwed"
section: "1"
letter: "r"
url: "/docs/linux/man/1-r-li-cwed/"
description: "r.li.cwed – Calculates contrast weighted edge density index on a raster map"
---

<p><i></i><b>r.li.cwed</b> - Calculates contrast weighted edge density index on a raster map</p> <h2>KEYWORDS</h2>
<p>raster, landscape structure analysis, patch index</p> <h2>SYNOPSIS</h2>
<p>r.li.cwed r.li.cwed --help r.li.cwed input=name config=name path=name output=name [--overwrite] [--help] [--verbose] [--quiet] [--ui]</p><h3>Flags:</h3><dl> 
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
<dt><b>path</b>=<i>name</i> <b>[required]</b></dt> 
<dd>Name of file that contains the weight to calculate the index</dd> 
<dt><b>output</b>=<i>name</i> <b>[required]</b></dt> 
<dd>Name for output raster map</dd>
</dl><h2>DESCRIPTION</h2>
<p><i>r.li.cwed</i> (contrast weighted edge density) calculates the edge density between patch types specified:</p>
<p>with:</p> <ul> <li><b>k</b>: attribute</li> <li><b>m</b>: number of non-null attributes in the sampling area</li> <li><b>eik</b>: total length of edge in landscape between patch types i and k</li> <li><b> dik</b>: dissimilarity (edge contrast weight) between patch types i and k</li> <li><b>Area</b>: total landscape area</li>
</ul><p>The input file contains a row for each couple of patch type that we want to consider in the calculation. Each row must be saved using this syntax:
<br/>
patchType1,patchType2,dissimilarityBetweenPatchType1andPatchType2</p><h2>NOTES</h2>
<p>Do not use absolute path names for the <b>config</b> and <b>output</b> file/map parameters. If the &quot;moving window&quot; method was selected in <b>g.gui.rlisetup</b>, then the output will be a raster map, otherwise an ASCII file will be generated in the folder C:\Users\userxy\AppData\Roaming\GRASS8\r.li\output\ (MS-Windows) or $HOME/.grass8/r.li/output/ (GNU/Linux).</p>
<p>If the sample area contains only NULL values it is considered to have 0 patch and CWED=0. If Area is 0 <i>r.li.cwed</i> returns -1. This is only possible if the map is masked. <br/> If you want to change these -1 values to NULL, run subsequently on the resulting map: <br/>
</p>
<pre>r.null setnull=-1 input=my_map
</pre><p>after index calculation.</p><h2>EXAMPLES</h2>
<p>To calculate the contrast weighted edge density index on map <i>my_map</i>, using <i>my_conf</i> configuration file (previously defined with <i>g.gui.rlisetup</i>) and saving results in <i>my_out</i>, run: <br/>
</p>
<pre>r.li.cwed input=my_map conf=my_conf output=my_out \
          path=/path/to/weights.csv
</pre><p>Example for input &quot;weights.csv&quot; file: <br/>
</p>
<pre>12,16,0.65
44,123,0.32
56,12,0.54
23,66,0.99
</pre> <h2>SEE ALSO</h2>
<p><i></i> <i>r.li (package overview),</i> <i>g.gui.rlisetup</i> <i></i></p> <h2>REFERENCES</h2>
<p>McGarigal, K., and B. J. Marks. 1995. FRAGSTATS: spatial pattern analysis program for quantifying landscape structure. USDA For. Serv. Gen. Tech. Rep. PNW-351. (PDF)</p> <h2>AUTHORS</h2>
<p>Serena Pallecchi, student of Computer Science University of Pisa (Italy). <br/> Commission from Faunalia Pontedera (PI), Italy (www.faunalia.it) <br/> Markus Metz</p> <h2>SOURCE CODE</h2>
<p>Available at: r.li.cwed source code (history)</p>
<p>Latest change: Friday Apr 17 01:04:26 2026 in commit: 32a143358df26b2e518b03c7e0d79541e8d1e5b1</p>
<p>Main index | Raster index | Topics index | Keywords index | Graphical index | Full index</p>
<p>© 2003-2026 GRASS Development Team, GRASS 8.5.0 Reference Manual</p>
