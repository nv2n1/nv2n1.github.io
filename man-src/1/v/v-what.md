---
title: "v.what(1)"
name: "v-what"
section: "1"
letter: "v"
url: "/docs/linux/man/1-v-what/"
description: "v.what – Queries a vector map at given locations."
---

<p><i></i><b>v.what</b> - Queries a vector map at given locations.</p> <h2>KEYWORDS</h2>
<p>vector, querying, position</p> <h2>SYNOPSIS</h2>
<p>v.what v.what --help v.what [-aidgjm] map=name[,name,...] [layer=string[,string,...]] [type=string[,string,...]] coordinates=east,north [distance=float] [columns=name[,name,...]] [format=name] [--help] [--verbose] [--quiet] [--ui]</p><h3>Flags:</h3><dl> 
<dt><b>-a</b></dt> 
<dd>Print attribute information</dd> 
<dt><b>-i</b></dt> 
<dd>Print attribute database connection information</dd> 
<dt><b>-d</b></dt> 
<dd>Print topological information (debugging) <br/> Prints internal information for topology debugging</dd> 
<dt><b>-g</b></dt> 
<dd>Print the stats in shell script style [deprecated] <br/> This flag is deprecated and will be removed in a future release. Use format=shell instead.</dd> 
<dt><b>-j</b></dt> 
<dd>Print the stats in JSON [deprecated] <br/> This flag is deprecated and will be removed in a future release. Use format=json instead.</dd> 
<dt><b>-m</b></dt> 
<dd>Print multiple features for each map if they meet the criteria <br/> For JSON, this places features under a &quot;features&quot; key</dd> 
<dt><b>--help</b></dt> 
<dd>Print usage summary</dd> 
<dt><b>--verbose</b></dt> 
<dd>Verbose module output</dd> 
<dt><b>--quiet</b></dt> 
<dd>Quiet module output</dd> 
<dt><b>--ui</b></dt> 
<dd>Force launching GUI dialog</dd>
</dl><h3>Parameters:</h3><dl> 
<dt><b>map</b>=<i>name[,</i><i>name</i>,...] <b>[required]</b></dt> 
<dd>Name of vector map(s)</dd> 
<dt><b>layer</b>=<i>string[,</i><i>string</i>,...]</dt> 
<dd>Layer number or name (’-1’ for all layers) <br/> A single vector map can be connected to multiple database tables. This number determines which table to use. When used with direct OGR access this is the layer name. <br/> Default: <i>-1</i></dd> 
<dt><b>type</b>=<i>string[,</i><i>string</i>,...]</dt> 
<dd>Input feature type <br/> Options: <i>point, line, boundary, centroid, area, face, kernel</i> <br/> Default: <i>point,line,area,face</i></dd> 
<dt><b>coordinates</b>=<i>east,north</i> <b>[required]</b></dt> 
<dd>Coordinates for query <br/> ’-’ for standard input</dd> 
<dt><b>distance</b>=<i>float</i></dt> 
<dd>Query threshold distance <br/> Default: <i>0</i></dd> 
<dt><b>columns</b>=<i>name[,</i><i>name</i>,...]</dt> 
<dd>Name of attribute column(s) <br/> Default: all columns</dd> 
<dt><b>format</b>=<i>name</i></dt> 
<dd>Output format <br/> Options: <i>plain, shell, json</i> <br/> <b>plain</b>: Plain text output <br/> <b>shell</b>: shell script style output <br/> <b>json</b>: JSON (JavaScript Object Notation)</dd>
</dl><h2>DESCRIPTION</h2>
<p><i>v.what</i> outputs the category number value(s) associated with user-specified location(s) in user-specified vector map layer(s). This module was derived from the <i>d.what.vect</i> module by removing all interactive code and modification of the output for easy parsing. Using the <i>-g</i> flag generates script-style output which is easily parsable.</p> <h2>EXAMPLE</h2>
<p>North Carolina sample dataset example:</p>
<p>Query polygon at given position: <br/>
</p>
<pre>v.what zipcodes_wake coordinates=637502.25,221744.25
</pre>
<p>Find closest hospital to given position within given distance (search radius): <br/>
</p>
<pre>v.what hospitals coordinates=542690.4,204802.7 distance=2000000
</pre> <h2>SEE ALSO</h2>
<p><i></i> <i>d.what.rast,</i> <i>d.what.vect,</i> <i>v.rast.stats,</i> <i>v.vect.stats,</i> <i>v.what.rast,</i> <i>v.what.rast3,</i> <i>v.what.vect</i> <i></i></p> <h2>AUTHOR</h2>
<p>Trevor Wiens <br/> Edmonton, Alberta, Canada</p> <h2>SOURCE CODE</h2>
<p>Available at: v.what source code (history)</p>
<p>Latest change: Sunday Oct 19 06:41:19 2025 in commit: 3852c52a6ee5ed16ab7c0d2129951ff2d4badb8b</p>
<p>Main index | Vector index | Topics index | Keywords index | Graphical index | Full index</p>
<p>© 2003-2026 GRASS Development Team, GRASS 8.5.0 Reference Manual</p>
