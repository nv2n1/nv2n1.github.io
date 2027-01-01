---
title: "r.distance(1)"
name: "r-distance"
section: "1"
letter: "r"
url: "/docs/linux/man/1-r-distance/"
description: "r.distance – Locates the closest points between objects in two raster maps."
---

<p><i></i><b>r.distance</b> - Locates the closest points between objects in two raster maps.</p> <h2>KEYWORDS</h2>
<p>raster, distance</p> <h2>SYNOPSIS</h2>
<p>r.distance r.distance --help r.distance [-lon] map=name1,name2[,name1,name2,...] [separator=character] [sort=string] format=name [--help] [--verbose] [--quiet] [--ui]</p><h3>Flags:</h3><dl> 
<dt><b>-l</b></dt> 
<dd>Include category labels in the output</dd> 
<dt><b>-o</b></dt> 
<dd>Report zero distance if rasters are overlapping</dd> 
<dt><b>-n</b></dt> 
<dd>Report null objects as *</dd> 
<dt><b>--help</b></dt> 
<dd>Print usage summary</dd> 
<dt><b>--verbose</b></dt> 
<dd>Verbose module output</dd> 
<dt><b>--quiet</b></dt> 
<dd>Quiet module output</dd> 
<dt><b>--ui</b></dt> 
<dd>Force launching GUI dialog</dd>
</dl><h3>Parameters:</h3><dl> 
<dt><b>map</b>=<i>name1,name2[,</i><i>name1,name2</i>,...] <b>[required]</b></dt> 
<dd>Name of two input raster maps for computing inter-class distances</dd> 
<dt><b>separator</b>=<i>character</i></dt> 
<dd>Field separator <br/> Special characters: pipe, comma, space, tab, newline</dd> 
<dt><b>sort</b>=<i>string</i></dt> 
<dd>Sort output by distance <br/> Default: sorted by categories <br/> Options: <i>asc, desc</i> <br/> <b>asc</b>: Sort by distance in ascending order <br/> <b>desc</b>: Sort by distance in descending order</dd> 
<dt><b>format</b>=<i>name</i> <b>[required]</b></dt> 
<dd>Output format <br/> Options: <i>plain, csv, json</i> <br/> Default: <i>plain</i> <br/> <b>plain</b>: Human readable text output <br/> <b>csv</b>: CSV (Comma Separated Values) <br/> <b>json</b>: JSON (JavaScript Object Notation)</dd>
</dl><h2>DESCRIPTION</h2>
<p><i>r.distance</i> locates the closest points between &quot;objects&quot; in two raster maps. An &quot;object&quot; is defined as all the grid cells that have the same category number, and closest means having the shortest &quot;straight-line&quot; distance. The cell centers are considered for the distance calculation (two adjacent grid cells have the distance between their cell centers).</p>
<p>The output is an ascii list, one line per pair of objects, in the following form: <br/>
</p>
<pre>cat1:cat2:distance:east1:north1:east2:north2
</pre>
<dl> 
<dt><b>cat1</b> </dt> 
<dd>Category number from map1</dd> 
<dt><b>cat2</b> </dt> 
<dd>Category number from map2</dd> 
<dt><b>distance</b> </dt> 
<dd>The distance in meters between &quot;cat1&quot; and &quot;cat2&quot;</dd> 
<dt><b>east1,north1</b> </dt> 
<dd>The coordinates of the grid cell &quot;cat1&quot; which is closest to &quot;cat2&quot;</dd> 
<dt><b>east2,north2</b> </dt> 
<dd>The coordinates of the grid cell &quot;cat2&quot; which is closest to &quot;cat1&quot;</dd>
</dl> <h3>Flags</h3>
<p><b>-l</b> The -l flag outputs the category labels of the matched raster objects at the beginning of the line, if they exist.</p>
<p><b>-o</b> The -o flag reports zero distance if the input rasters are overlapping.</p> <h2>NOTES</h2>
<p>The output format lends itself to filtering. For example, to &quot;see&quot; lines connecting each of the category pairs in two maps, filter the output using awk and then into <i>d.graph</i>:</p>

<pre>r.distance map=map1,map2 | \
  awk -F: ’{print &quot;move&quot;,$4,$5,&quot;\ndraw&quot;,$6,$7}’ | d.graph -m
</pre>
<p>To create a vector map of all the &quot;map1&quot; coordinates, filter the output into awk and then into <i>v.in.ascii</i>:</p>

<pre>r.distance map=map1,map2 | \
  awk -F: ’{print $4,$5}’ | v.in.ascii format=point output=name separator=space
</pre> <h2>SEE ALSO</h2>
<p><i></i> <i>r.buffer,</i> <i>r.cost,</i> <i>r.drain,</i> <i>r.grow,</i> <i>r.grow.distance,</i> <i>v.distance</i> <i></i></p> <h2>AUTHOR</h2>
<p>Michael Shapiro, U.S. Army Construction Engineering Research Laboratory</p> <h2>SOURCE CODE</h2>
<p>Available at: r.distance source code (history)</p>
<p>Latest change: Saturday Oct 11 04:38:40 2025 in commit: 3dd71f5fab83b72a2db2da959fe075c5b3b52200</p>
<p>Main index | Raster index | Topics index | Keywords index | Graphical index | Full index</p>
<p>© 2003-2026 GRASS Development Team, GRASS 8.5.0 Reference Manual</p>
