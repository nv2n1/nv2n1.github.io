---
title: "v.centroids(1)"
name: "v-centroids"
section: "1"
letter: "v"
url: "/docs/linux/man/1-v-centroids/"
description: "v.centroids – Adds missing centroids to closed boundaries."
---

<p><i></i><b>v.centroids</b> - Adds missing centroids to closed boundaries.</p> <h2>KEYWORDS</h2>
<p>vector, centroid, area</p> <h2>SYNOPSIS</h2>
<p>v.centroids v.centroids --help v.centroids input=name output=name [option=string] [layer=string] [cat=integer] [step=integer] [--overwrite] [--help] [--verbose] [--quiet] [--ui]</p><h3>Flags:</h3><dl> 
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
<dt><b>output</b>=<i>name</i> <b>[required]</b></dt> 
<dd>Name for output vector map</dd> 
<dt><b>option</b>=<i>string</i></dt> 
<dd>Action to be taken <br/> Options: <i>add</i> <br/> Default: <i>add</i></dd> 
<dt><b>layer</b>=<i>string</i></dt> 
<dd>Layer number or name <br/> Vector features can have category values in different layers. This number determines which layer to use. When used with direct OGR access this is the layer name. <br/> Default: <i>1</i></dd> 
<dt><b>cat</b>=<i>integer</i></dt> 
<dd>Category number starting value <br/> Default: <i>1</i></dd> 
<dt><b>step</b>=<i>integer</i></dt> 
<dd>Category increment <br/> Default: <i>1</i></dd>
</dl><h2>DESCRIPTION</h2>
<p>In GRASS, a centroid is a point within a closed ring of boundaries. A vector area is defined as composite entity consisting of a set of closed boundaries and a centroid. The attribute information associated with this area is linked to the centroid. The <i>v.centroids</i> module adds centroids to closed boundaries in the <b>input</b> file and assigns a category number to them. The starting value as well as the increment size may be set using optional parameters.</p>
<p>Multiple attributes may be linked to a single vector entity through numbered fields referred to as layers. Refer to <i>v.category</i> for more details, as <i>v.centroids</i> is simply a frontend to that module.</p>
<p>The boundary itself is often stored without any category reference as it can mark the border between two adjacent areas. Thus it would be ambiguous as to which feature the attribute would belong. In some cases it may, for example, represent a road between two parcels of land. In this case it is entirely appropriate for the boundary to contain category information.</p> <h2>EXAMPLES</h2>
<p>Create an area from a closed line using North Carolina sample dataset: <br/>
</p>
<pre>v.type input=busroute11 output=busroute11_boundary from_type=line to_type=boundary
v.centroids input=busroute11_boundary output=busroute11_area
</pre><p><i>Figure: Creating area from closed line</i></p> <h2>SEE ALSO</h2>
<p><i></i> <i>v.category</i> <i></i></p> <h2>AUTHORS</h2>
<p>module: M. Hamish Bowman, Dept. Marine Science, Otago University, New Zealand <br/> help page: Trevor Wiens</p> <h2>SOURCE CODE</h2>
<p>Available at: v.centroids source code (history)</p>
<p>Latest change: Friday Aug 08 09:39:19 2025 in commit: ed72c71d8580e872cd6fd345c84a15c324764465</p>
<p>Main index | Vector index | Topics index | Keywords index | Graphical index | Full index</p>
<p>© 2003-2026 GRASS Development Team, GRASS 8.5.0 Reference Manual</p>
