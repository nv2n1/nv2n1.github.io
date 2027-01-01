---
title: "v.split(1)"
name: "v-split"
section: "1"
letter: "v"
url: "/docs/linux/man/1-v-split/"
description: "v.split – Splits vector lines to shorter segments."
---

<p><i></i><b>v.split</b> - Splits vector lines to shorter segments.</p> <h2>KEYWORDS</h2>
<p>vector, geometry, densification, node, segment, vertex</p> <h2>SYNOPSIS</h2>
<p>v.split v.split --help v.split [-nf] input=name [layer=string] output=name [length=float] [units=string] [vertices=integer] [--overwrite] [--help] [--verbose] [--quiet] [--ui]</p><h3>Flags:</h3><dl> 
<dt><b>-n</b></dt> 
<dd>Add new vertices, but do not split <br/> Applies only to ’length’ option</dd> 
<dt><b>-f</b></dt> 
<dd>Force segments to be exactly of given length, except for last one <br/> Applies only to ’length’ option</dd> 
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
<dd>Layer number or name (’-1’ for all layers) <br/> A single vector map can be connected to multiple database tables. This number determines which table to use. When used with direct OGR access this is the layer name. <br/> Default: <i>-1</i></dd> 
<dt><b>output</b>=<i>name</i> <b>[required]</b></dt> 
<dd>Name for output vector map</dd> 
<dt><b>length</b>=<i>float</i></dt> 
<dd>Maximum segment length</dd> 
<dt><b>units</b>=<i>string</i></dt> 
<dd>Length units <br/> Options: <i>map, meters, kilometers, feet, surveyfeet, miles, nautmiles</i> <br/> Default: <i>map</i></dd> 
<dt><b>vertices</b>=<i>integer</i></dt> 
<dd>Maximum number of vertices in segment</dd>
</dl><h2>DESCRIPTION</h2>
<p><i>v.split</i> splits vector lines into shorter segments using a maximal distance between nodes. The resulting length of all segments is expected to be equal and not higher than the given <b>length</b> parameter.</p> <h2>NOTES</h2>
<p><i>v.split</i> does not change the layer, nor the category information, nor the attribute table links of the original file. It just splits each line in segments and attributes the same category to all segments of the same original line. As the attribute table is linked to the features with their category as key, all segments originating from the same original line are linked to the same line in the original attribute table which is just copied to the new map.</p> <h3>Notes on individual segment information</h3>
<p>When running <i>v.to.db</i> on a map produced by <i>v.split</i>, <i>v.to.db</i> will add length information for each segment in its respective attribute line, but since all the segments of the same original line share the same attribute table line, it only gets updated once.</p>
<p>To obtain the length of each segment, the user will have to attribute different category values to each of them. The best way to do this on a separate layer, using <i>v.category</i> <br/>
</p>
<pre>v.category v_split op=add layer=2 output=v_split_2
</pre><p>and then run the following commands on the new layer 2:
</p><pre>v.db.addtable v_split_2 layer=2
v.db.addcolumn map=v_split_2 column=&quot;length double precision&quot; layer=2
v.to.db map=v_split_2 type=line option=length columns=length units=meters layer=2
</pre><p>To link the new segments in the new layer to the original segments, use:
</p><pre>v.db.addcolumn map=v_split_2 layer=2 column=&quot;cat_1 int&quot;
v.to.db map=v_split_2 layer=2 option=query query_layer=1 query_column=cat columns=cat_1
</pre> <h2>EXAMPLES</h2>
<p>The examples are based on the North Carolina sample data.</p> <h3>Example 1: Inserting nodes to railroad lines map</h3>
<pre># extract one railroad line for this example
v.extract input=railroads output=myrr cats=1
# show line, category, direction (to find the beginning)
g.region vector=myrr
d.erase
d.vect myrr display=shape,cat,dir
# insert nodes at a distance not longer than 1000m
v.split input=myrr output=myrr_split_1km length=1000
d.vect myrr_split_1km display=shape,topo
</pre>
<p>Note: In case that the vector line data are not polylines, generate first polylines as the second step, eg.: <br/>
</p>
<pre># join segments into polyline
v.build.polylines input=myrr output=myrr_polylines
# regenerate categories
v.category input=myrr_polylines output=myrailroads option=add
</pre> <h3>Example 2: Inserting vertices to railroad lines map</h3>
<p>Note: first run the two steps from example 1. <br/>
</p>
<pre># insert vertices at a distance not longer than 1000m
v.split -n input=myrr output=myrr_split length=1000
d.vect myrr_split display=shape,topo
</pre> <h2>SEE ALSO</h2>
<p><i></i> <i>v.edit,</i> <i>v.build.polylines,</i> <i>v.to.points,</i> <i>v.segment</i> <i></i></p> <h2>AUTHOR</h2>
<p>Radim Blazek</p> <h2>SOURCE CODE</h2>
<p>Available at: v.split source code (history)</p>
<p>Latest change: Friday Feb 07 19:16:09 2025 in commit: a82a39f673b97fafcfce1604dc3e6015cb96487a</p>
<p>Main index | Vector index | Topics index | Keywords index | Graphical index | Full index</p>
<p>© 2003-2026 GRASS Development Team, GRASS 8.5.0 Reference Manual</p>
