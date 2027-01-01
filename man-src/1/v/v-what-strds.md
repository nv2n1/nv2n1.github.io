---
title: "v.what.strds(1)"
name: "v-what-strds"
section: "1"
letter: "v"
url: "/docs/linux/man/1-v-what-strds/"
description: "v.what.strds – Uploads space time raster dataset values at positions of vector points to the table."
---

<p><i></i><b>v.what.strds</b> - Uploads space time raster dataset values at positions of vector points to the table.</p> <h2>KEYWORDS</h2>
<p>vector, temporal, sampling, position, querying, attribute table, time</p> <h2>SYNOPSIS</h2>
<p>v.what.strds v.what.strds --help v.what.strds [-u] input=name strds=name[,name,...] [output=name] [where=sql_query] [t_where=sql_query] [--overwrite] [--help] [--verbose] [--quiet] [--ui]</p><h3>Flags:</h3><dl> 
<dt><b>-u</b></dt> 
<dd>Update attribute table of input vector map <br/> Instead of creating a new vector map update the attribute table with value(s)</dd> 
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
<dd>Name of input vector map <br/> Or data source for direct OGR access</dd> 
<dt><b>strds</b>=<i>name[,</i><i>name</i>,...] <b>[required]</b></dt> 
<dd>Name of the input space time raster datasets</dd> 
<dt><b>output</b>=<i>name</i></dt> 
<dd>Name for output vector map</dd> 
<dt><b>where</b>=<i>sql_query</i></dt> 
<dd>WHERE conditions of SQL statement without ’where’ keyword <br/> Example: income &lt; 1000 and population &gt;= 10000</dd> 
<dt><b>t_where</b>=<i>sql_query</i></dt> 
<dd>WHERE conditions of SQL statement without ’where’ keyword used in the temporal GIS framework <br/> Example: start_time &gt; ’2001-01-01 12:30:00’</dd>
</dl><h2>DESCRIPTION</h2>
<p><i>v.what.strds</i> retrieves raster values from a given space-time raster datasets (STRDS) using a point vector map.</p> <h2>NOTES</h2>
<p>TBD.</p> <h2>EXAMPLES</h2>
<pre>v.what.strds input=mypoints strds=mystrds output=newvector
</pre> <h2>SEE ALSO</h2>
<p><i></i> <i>v.what.rast,</i> <i>t.vect.observe.strds</i> <i></i></p> <h2>AUTHOR</h2>
<p>Luca Delucchi</p> <h2>SOURCE CODE</h2>
<p>Available at: v.what.strds source code (history)</p>
<p>Latest change: Friday Feb 07 19:16:09 2025 in commit: a82a39f673b97fafcfce1604dc3e6015cb96487a</p>
<p>Main index | Vector index | Topics index | Keywords index | Graphical index | Full index</p>
<p>© 2003-2026 GRASS Development Team, GRASS 8.5.0 Reference Manual</p>
