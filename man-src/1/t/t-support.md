---
title: "t.support(1)"
name: "t-support"
section: "1"
letter: "t"
url: "/docs/linux/man/1-t-support/"
description: "t.support – Modifies the metadata of a space time dataset."
---

<p><i></i><b>t.support</b> - Modifies the metadata of a space time dataset.</p> <h2>KEYWORDS</h2>
<p>temporal, metadata, time</p> <h2>SYNOPSIS</h2>
<p>t.support t.support --help t.support [-mu] input=name [semantictype=string] [type=name] [title=string] [description=string] [aggr_type=string] [--help] [--verbose] [--quiet] [--ui]</p><h3>Flags:</h3><dl> 
<dt><b>-m</b></dt> 
<dd>Update the metadata information and spatial extent of registered maps from the GRASS spatial database <br/> Check for removed maps and delete them from the temporal database and all effected space time datasets</dd> 
<dt><b>-u</b></dt> 
<dd>Update metadata information, temporal and spatial extent from registered maps based on database entries.</dd> 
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
<dd>Name of the input space time dataset</dd> 
<dt><b>semantictype</b>=<i>string</i></dt> 
<dd>Semantic type of the space time dataset <br/> Options: <i>min, max, sum, mean</i> <br/> Default: <i>mean</i></dd> 
<dt><b>type</b>=<i>name</i></dt> 
<dd>Type of the input space time dataset <br/> Options: <i>strds, stvds, str3ds</i> <br/> Default: <i>strds</i></dd> 
<dt><b>title</b>=<i>string</i></dt> 
<dd>Title of the space time dataset</dd> 
<dt><b>description</b>=<i>string</i></dt> 
<dd>Description of the space time dataset</dd> 
<dt><b>aggr_type</b>=<i>string</i></dt> 
<dd>Aggregation type of the space time raster or 3D raster dataset</dd>
</dl><h2>DESCRIPTION</h2>
<p>The <i>t.support</i> module is dedicated to modify and update the metadata of a space time dataset.</p>
<p>The title, description and the semantic type can be modified.</p>
<p>The flag <i>-u</i> allows updating the STDS metadata from registered map layers. This is useful in case the map layers have been modified without using temporal commands.</p>
<p>The flag <i>-m</i> will update the metadata from registered maps, but also checks if the registered map layers have been removed from the spatial database. It deletes missing map layers from the space time dataset register table and the temporal database.</p> <h2>EXAMPLES</h2>
<p>Modification of title and description of space time raster dataset <i>A</i>.</p>

<pre>t.support type=strds input=tempmean_monthly title=&quot;Monthly temperature for North Carolina&quot; \
          description=&quot;Dataset with monthly temperature for North Carolina&quot;
</pre>
<p>Update the metadata of space time raster dataset <i>A</i> and check for removed map layers.</p>

<pre>t.support -m type=strds input=tempmean_monthly
</pre> <h2>SEE ALSO</h2>
<p><i></i> <i>t.create,</i> <i>t.info</i> <i></i></p> <h2>AUTHOR</h2>
<p>Sören Gebbert, Thünen Institute of Climate-Smart Agriculture</p> <h2>SOURCE CODE</h2>
<p>Available at: t.support source code (history)</p>
<p>Latest change: Thursday Dec 18 07:11:47 2025 in commit: cf870a5e49fd2643a55de543467edf5c2e61d640</p>
<p>Main index | Temporal index | Topics index | Keywords index | Graphical index | Full index</p>
<p>© 2003-2026 GRASS Development Team, GRASS 8.5.0 Reference Manual</p>
