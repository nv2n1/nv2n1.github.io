---
title: "t.vect.list(1)"
name: "t-vect-list"
section: "1"
letter: "t"
url: "/docs/linux/man/1-t-vect-list/"
description: "t.vect.list – Lists registered maps of a space time vector dataset."
---

<p><i></i><b>t.vect.list</b> - Lists registered maps of a space time vector dataset.</p> <h2>KEYWORDS</h2>
<p>temporal, map management, vector, list, time</p> <h2>SYNOPSIS</h2>
<p>t.vect.list t.vect.list --help t.vect.list [-u] input=name [order=string[,string,...]] [columns=string[,string,...]] [where=sql_query] [method=string] format=name [separator=character] [output=name] [--overwrite] [--help] [--verbose] [--quiet] [--ui]</p><h3>Flags:</h3><dl> 
<dt><b>-u</b></dt> 
<dd>Suppress printing of column names</dd> 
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
<dd>Name of the input space time vector dataset</dd> 
<dt><b>order</b>=<i>string[,</i><i>string</i>,...]</dt> 
<dd>Sort the space time dataset by category <br/> Options: <i>id, name, layer, creator, mapset, temporal_type, creation_time, start_time, end_time, north, south, west, east, points, lines, boundaries, centroids, faces, kernels, primitives, nodes, areas, islands, holes, volumes</i> <br/> Default: <i>start_time</i></dd> 
<dt><b>columns</b>=<i>string[,</i><i>string</i>,...]</dt> 
<dd>Columns to be printed to stdout <br/> Options: <i>id, name, layer, creator, mapset, temporal_type, creation_time, start_time, end_time, north, south, west, east, points, lines, boundaries, centroids, faces, kernels, primitives, nodes, areas, islands, holes, volumes</i> <br/> Default: <i>name,layer,mapset,start_time,end_time</i></dd> 
<dt><b>where</b>=<i>sql_query</i></dt> 
<dd>WHERE conditions of SQL statement without ’where’ keyword used in the temporal GIS framework <br/> Example: start_time &gt; ’2001-01-01 12:30:00’</dd> 
<dt><b>method</b>=<i>string</i></dt> 
<dd>Method used for data listing <br/> Options: <i>cols, comma, delta, deltagaps, gran</i> <br/> Default: <i>cols</i></dd> 
<dt><b>format</b>=<i>name</i> <b>[required]</b></dt> 
<dd>Output format <br/> Options: <i>plain, line, json, yaml, csv</i> <br/> Default: <i>plain</i> <br/> <b>plain</b>: Plain text output <br/> <b>line</b>: Comma separated list of map names <br/> <b>json</b>: JSON (JavaScript Object Notation) <br/> <b>yaml</b>: YAML (YAML Ain’t Markup Language) <br/> <b>csv</b>: CSV (Comma Separated Values)</dd> 
<dt><b>separator</b>=<i>character</i></dt> 
<dd>Field separator character between the output columns <br/> Special characters: pipe, comma, space, tab, newline <br/> Default: <i>pipe</i></dd> 
<dt><b>output</b>=<i>name</i></dt> 
<dd>Name for output file</dd>
</dl><h2>DESCRIPTION</h2>
<p>The <i>t.vect.list</i> module provides the same functionality as t.rast.list, the only difference is the vector map layer metadata.</p> <h2>EXAMPLE</h2> <h3>Default query</h3>
<p>This example show a relative space time vector dataset with the first three maps with a range of years, instead the last five are valid only for one year: <br/>
</p>
<pre>t.vect.list shoreline@shoreline
name|layer|mapset|start_time|end_time
shoreline_1849_1873|None|shoreline|1849|1873
shoreline_1925_1946|None|shoreline|1925|1946
shoreline_1970_1988|None|shoreline|1970|1988
shoreline_1997|None|shoreline|1997|None
shoreline_1998|None|shoreline|1998|None
shoreline_2003|None|shoreline|2003|None
shoreline_2004|None|shoreline|2004|None
shoreline_2009|None|shoreline|2009|None
</pre> <h3>Using method option</h3>
<p>Method option is able to show vector in different way. By default <i>cols</i> value is used, the value <i>deltagaps</i> will print the delta between maps and also the gaps if they exist (like in this example). <br/>
</p>
<pre>t.vect.list method=deltagaps input=shoreline
id|name|layer|mapset|start_time|end_time|interval_length|distance_from_begin
shoreline_1849_1873@shoreline|shoreline_1849_1873|None|shoreline|1849|1873|24|0
None|None|None|None|1873|1925|52|24
shoreline_1925_1946@shoreline|shoreline_1925_1946|None|shoreline|1925|1946|21|76
None|None|None|None|1946|1970|24|97
shoreline_1970_1988@shoreline|shoreline_1970_1988|None|shoreline|1970|1988|18|121
None|None|None|None|1988|1997|9|139
shoreline_1997@shoreline|shoreline_1997|None|shoreline|1997|None|None|148
None|None|None|None|1997|1998|1|148
shoreline_1998@shoreline|shoreline_1998|None|shoreline|1998|None|None|149
None|None|None|None|1998|2003|5|149
shoreline_2003@shoreline|shoreline_2003|None|shoreline|2003|None|None|154
None|None|None|None|2003|2004|1|154
shoreline_2004@shoreline|shoreline_2004|None|shoreline|2004|None|None|155
None|None|None|None|2004|2009|5|155
shoreline_2009@shoreline|shoreline_2009|None|shoreline|2009|None|None|160
</pre> <h2>SEE ALSO</h2>
<p><i></i> <i>g.list,</i> <i>t.create,</i> <i>t.info,</i> <i>t.list,</i> <i>t.rast.list,</i> <i>t.rast3d.list</i> <i></i></p> <h2>AUTHOR</h2>
<p>Sören Gebbert</p> <h2>SOURCE CODE</h2>
<p>Available at: t.vect.list source code (history)</p>
<p>Latest change: Thursday Feb 19 08:17:16 2026 in commit: f29eb55d509a61ac9fd053465a4db5d2e54b67b8</p>
<p>Main index | Temporal index | Topics index | Keywords index | Graphical index | Full index</p>
<p>© 2003-2026 GRASS Development Team, GRASS 8.5.0 Reference Manual</p>
