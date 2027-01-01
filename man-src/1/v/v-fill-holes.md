---
title: "v.fill.holes(1)"
name: "v-fill-holes"
section: "1"
letter: "v"
url: "/docs/linux/man/1-v-fill-holes/"
description: "v.fill.holes – Fill holes in areas by keeping only outer boundaries"
---

<p><i></i><b>v.fill.holes</b> - Fill holes in areas by keeping only outer boundaries</p> <h2>KEYWORDS</h2>
<p>vector, geometry, fill, exterior, ring, perimeter</p> <h2>SYNOPSIS</h2>
<p>v.fill.holes v.fill.holes --help v.fill.holes input=name [layer=string] [cats=range] [where=sql_query] output=name [--overwrite] [--help] [--verbose] [--quiet] [--ui]</p><h3>Flags:</h3><dl> 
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
<dt><b>layer</b>=<i>string</i></dt> 
<dd>Layer number or name <br/> Vector features can have category values in different layers. This number determines which layer to use. When used with direct OGR access this is the layer name. <br/> Default: <i>1</i></dd> 
<dt><b>cats</b>=<i>range</i></dt> 
<dd>Category values <br/> Example: 1,3,7-9,13</dd> 
<dt><b>where</b>=<i>sql_query</i></dt> 
<dd>WHERE conditions of SQL statement without ’where’ keyword <br/> Example: income &lt; 1000 and population &gt;= 10000</dd> 
<dt><b>output</b>=<i>name</i> <b>[required]</b></dt> 
<dd>Name for output vector map</dd>
</dl><h2>DESCRIPTION</h2>
<p><i>v.fill.holes</i> fills empty spaces inside areas, specifically it preserves areas with centroids while areas without centroids, which typically represent holes, are removed. <i>v.fill.holes</i> goes over all areas in a vector map and it preserves only outer boundaries of each area while removing inner boundaries which are considered holes. The holes become part of the area which contained them. No boundaries of these holes are preserved. <br/> <i></i> <i>Figure: Holes inside areas are removed. (a) Original areas with holes and (b) the same areas but with holes filled.</i> <i></i> In case areas have empty space in between them, i.e., there are holes in the overall coverage, but not in the areas themselves, <i>v.fill.holes</i> can’t assign this empty space to either of these areas because it does not know which area this empty space should belong to. If the space needs to be filled, this can be resolved by merging the areas around the empty space into one by dissolving their common boundaries. This turns the empty space into a hole inside one single area which turns the situation into a case of one area with a hole. <br/> <i></i> <i>Figure: Empty space in between two areas does not belong to either area,</i> <i>so it is filled only after the boundaries between areas are dissolved,</i> <i>i.e., areas merged into one.</i> <i>(a) Original areas with space in between,</i> <i>(b) one area with a hole after dissolving the common boundary, and</i> <i>(c) hole filled.</i> <i></i></p> <h3>Topology</h3>
<p>Strictly speaking, in the GRASS topological model, an area is a closed boundary (or a series of connected closed boundaries) which may have a centroid. If it has a centroid, it is rendered as a filled area in displays and this is what is usually considered an area from the user perspective. These are the areas where <i>v.fill.holes</i> preserves the associated outer boundary (or boundaries). Other closed boundaries, i.e., those without a centroid, are not carried over to the output. All other features are removed including points and lines.</p> <h3>Attributes</h3>
<p>If a specific layer is selected, attributes for that layer are preserved for the areas based on the category or categories associated with each area. By default, layer number 1 is selected. In case there are attribute tables associated with other layers or attributes associated with categories of other features than areas with centroids, this attribute data is not carried over to the output just like the corresponding geometries.</p> <h2>EXAMPLE</h2>
<p>The <i>lakes</i> vector map in the North Carolina sample dataset represents islands inside lakes as areas distinguished by attributes. To demonstrate <i>v.fill.holes</i>, we will first extract only the lakes which will create holes where the islands were located. Then, we will fill the holes created in the lakes to get the whole perimeter of the lakes including islands. Remove the islands by extracting everything else (results in holes): <br/>
</p>
<pre>v.extract input=lakes where=&quot;FTYPE != ’ROCK/ISLAND’&quot; output=lakes_only
</pre>
<p>Remove the holes: <br/>
</p>
<pre>v.fill.holes input=lakes_only output=lakes_filled
</pre><p><i></i> <i>Figure: The filled lake (blue) and borders of the original lakes with islands removed (light blue).</i> <i>Figure shows a smaller area in the north of the data extent.</i> <i></i></p> <h2>SEE ALSO</h2> <ul> <li><i>v.dissolve</i> for removing common boundaries based on attributes,</li> <li><i>v.clean</i> for removing topological issues,</li> <li><i>r.fillnulls</i> for filling empty spaces in raster maps using interpolation,</li> <li><i>r.fill.stats</i> for filling empty spaces in raster maps using statistics.</li>
</ul> <h2>AUTHOR</h2>
<p>Vaclav Petras, NCSU Center for Geospatial Analytics, GeoForAll Lab</p> <h2>SOURCE CODE</h2>
<p>Available at: v.fill.holes source code (history)</p>
<p>Latest change: Friday Jun 20 15:13:04 2025 in commit: 9dd92f956684722d9ad0ff5f3e724b92cb8e1a5b</p>
<p>Main index | Vector index | Topics index | Keywords index | Graphical index | Full index</p>
<p>© 2003-2026 GRASS Development Team, GRASS 8.5.0 Reference Manual</p>
