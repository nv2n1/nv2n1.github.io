---
title: "v.report(1)"
name: "v-report"
section: "1"
letter: "v"
url: "/docs/linux/man/1-v-report/"
description: "v.report – Reports geometry statistics for vector maps."
---

<p><i></i><b>v.report</b> - Reports geometry statistics for vector maps.</p> <h2>KEYWORDS</h2>
<p>vector, geometry, statistics</p> <h2>SYNOPSIS</h2>
<p>v.report v.report --help v.report [-cd] map=name [layer=string] option=string [units=string] [sort=string] [separator=character] [--help] [--verbose] [--quiet] [--ui]</p><h3>Flags:</h3><dl> 
<dt><b>-c</b></dt> 
<dd>Do not include column names in output</dd> 
<dt><b>-d</b></dt> 
<dd>Report for geometries with no database records</dd> 
<dt><b>--help</b></dt> 
<dd>Print usage summary</dd> 
<dt><b>--verbose</b></dt> 
<dd>Verbose module output</dd> 
<dt><b>--quiet</b></dt> 
<dd>Quiet module output</dd> 
<dt><b>--ui</b></dt> 
<dd>Force launching GUI dialog</dd>
</dl><h3>Parameters:</h3><dl> 
<dt><b>map</b>=<i>name</i> <b>[required]</b></dt> 
<dd>Name of vector map <br/> Or data source for direct OGR access</dd> 
<dt><b>layer</b>=<i>string</i></dt> 
<dd>Layer number or name <br/> Vector features can have category values in different layers. This number determines which layer to use. When used with direct OGR access this is the layer name. <br/> Default: <i>1</i></dd> 
<dt><b>option</b>=<i>string</i> <b>[required]</b></dt> 
<dd>Value to calculate <br/> Options: <i>area, length, coor</i></dd> 
<dt><b>units</b>=<i>string</i></dt> 
<dd>Units <br/> Options: <i>miles, feet, meters, kilometers, acres, hectares, percent</i></dd> 
<dt><b>sort</b>=<i>string</i></dt> 
<dd>Sort the result <br/> Options: <i>asc, desc</i> <br/> <b>asc</b>: Sort in ascending order <br/> <b>desc</b>: Sort in descending order</dd> 
<dt><b>separator</b>=<i>character</i></dt> 
<dd>Field separator <br/> Special characters: pipe, comma, space, tab, newline <br/> Default: <i>pipe</i></dd>
</dl><h2>DESCRIPTION</h2>
<p><i>v.report</i> generates a table showing the area present in each of the categories of a user-selected data layer.</p>
<p>Area is given in hectares, square meters, and square kilometers. If the units option is used, area is given in acres, square feet, and square miles.</p>
<p>Feet and acre units are always reported in their common versions (i.e. the International Foot, exactly 5280 feet in a mile), even when the coordinate reference system’s standard map unit is the US Survey foot.</p>
<p><i>v.report</i> works on the full map data; therefore, the current region is ignored. If you wish to spatially limit the statistics, a map subset must be created with <i>v.in.region</i> and <i>v.overlay</i>, and then run <i>v.report</i> on the new map.</p> <h2>EXAMPLE</h2>
<p>North Carolina sample dataset: <br/>
</p>
<pre>v.report zipcodes_wake option=area units=hectares
</pre>
<p>In the output, there is an extra column added containing the results.</p> <h2>SEE ALSO</h2>
<p><i></i> <i>v.in.region,</i> <i>v.to.db,</i> <i>v.overlay</i> <i></i></p> <h2>AUTHOR</h2>
<p>Markus Neteler, GDF Hannover</p> <h2>SOURCE CODE</h2>
<p>Available at: v.report source code (history)</p>
<p>Latest change: Saturday Oct 11 04:38:40 2025 in commit: 3dd71f5fab83b72a2db2da959fe075c5b3b52200</p>
<p>Main index | Vector index | Topics index | Keywords index | Graphical index | Full index</p>
<p>© 2003-2026 GRASS Development Team, GRASS 8.5.0 Reference Manual</p>
