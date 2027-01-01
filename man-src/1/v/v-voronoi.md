---
title: "v.voronoi(1)"
name: "v-voronoi"
section: "1"
letter: "v"
url: "/docs/linux/man/1-v-voronoi/"
description: "v.voronoi – Creates a Voronoi diagram constrained to the extents of the current region from an input vector map containing points or centroids."
---

<p><i></i><b>v.voronoi</b> - Creates a Voronoi diagram constrained to the extents of the current region from an input vector map containing points or centroids.</p> <h2>KEYWORDS</h2>
<p>vector, geometry, triangulation, skeleton</p> <h2>SYNOPSIS</h2>
<p>v.voronoi v.voronoi --help v.voronoi [-aslt] input=name [layer=string] output=name [smoothness=float] [thin=float] [--overwrite] [--help] [--verbose] [--quiet] [--ui]</p><h3>Flags:</h3><dl> 
<dt><b>-a</b></dt> 
<dd>Create Voronoi diagram for input areas</dd> 
<dt><b>-s</b></dt> 
<dd>Extract skeletons for input areas</dd> 
<dt><b>-l</b></dt> 
<dd>Output tessellation as a graph (lines), not areas</dd> 
<dt><b>-t</b></dt> 
<dd>Do not create attribute table</dd> 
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
<dt><b>smoothness</b>=<i>float</i></dt> 
<dd>Factor for output smoothness <br/> Applies to input areas only. Smaller values produce smoother output but can cause numerical instability. <br/> Default: <i>0.25</i></dd> 
<dt><b>thin</b>=<i>float</i></dt> 
<dd>Maximum dangle length of skeletons <br/> Applies only to skeleton extraction. Default = -1 will extract the center line. <br/> Default: <i>-1</i></dd>
</dl><h2>DESCRIPTION</h2>
<p><i>v.voronoi</i> creates a Voronoi diagram (Thiessen polygons) from points or centroids.</p>
<p>The bounds of the output map are limited by the current region (see <i>g.region</i>).</p>
<p>The <i>-a</i> flag can be used to create a Voronoi diagram for areas.</p>
<p>The <i>-s</i> flag can be used to extract the center line of areas or skeletons of areas with <i>thin</i> &gt;= 0. Smaller values for the <i>thin</i> option will preserve more detail, while negative values will extract only the center line.</p> <h2>NOTES</h2>
<p><i>v.voronoi</i> suffers from numerical instability, results can sometimes contain many artefacts. When creating Voronoi diagrams for areas or skeletons for areas, it is highly recommended to simplify the areas first with <i>v.generalize</i>.</p>
<p>Voronoi diagrams may be used for nearest-neighbor flood filling. Give the centroids attributes (start with <i>v.db.addcolumn</i>), then optionally convert the result to a raster map with <i>v.to.rast</i>.</p>
<p>The extraction of skeletons and center lines with the <i>-s</i> flag is a brute force approach. Faster and more accurate algorithms to extract skeletons from areas exist but are not yet implemented. In the meantime, skeletons and center lines can be simplified with the Douglas-Peucker algorithm: <i>v.generalize method=douglas</i>.</p> <h2>EXAMPLE</h2> <h3>Voronoi diagram for points</h3>
<p>This example uses the hospitals in the North Carolina dataset. <br/>
</p>
<pre>g.region -p raster=elev_state_500m
v.voronoi input=hospitals output=hospitals_voronoi
</pre>
<p>Result: <br/> <i>Voronoi diagram for hospitals in North Carolina</i></p> <h3>Voronoi diagram for areas</h3>
<p>This example uses urban areas in the North Carolina dataset. <br/>
</p>
<pre>g.region -p n=162500 s=80000 w=727000 e=846000 res=500
v.voronoi input=urbanarea output=urbanarea_voronoi -a
</pre>
<p>Result: <br/> <i>Voronoi diagram for urban areas in North Carolina</i></p> <h3>Skeletons and center lines of areas</h3>
<p>This example uses urban areas in the North Carolina dataset. <br/>
</p>
<pre>g.region -p n=161000 s=135500 w=768500 e=805500 res=500
v.voronoi input=urbanarea output=urbanarea_centerline -s
v.voronoi input=urbanarea output=urbanarea_skeleton -s thin=2000
</pre>
<p>Result: <br/> <i>Skeleton (blue) and center line (red) for urban areas in North Carolina</i></p> <h2>REFERENCES</h2>
<p><i>Steve J. Fortune, (1987). A Sweepline Algorithm for</i> <i>Voronoi Diagrams, Algorithmica 2, 153-174</i> <i>(DOI).</i></p> <h2>SEE ALSO</h2>
<p><i></i> <i>g.region,</i> <i>v.delaunay,</i> <i>v.hull</i> <i></i></p>
<p>Voronoi diagram (Wikipedia)</p> <h2>AUTHORS</h2>
<p>James Darrell McCauley, Purdue University <br/> GRASS 5 update, improvements: Andrea Aime, Modena, Italy <br/> GRASS 5.7 update: Radim Blazek <br/> Markus Metz</p> <h2>SOURCE CODE</h2>
<p>Available at: v.voronoi source code (history)</p>
<p>Latest change: Sunday Jul 27 05:53:30 2025 in commit: da409580ef15011f3bac379c76d41101c9e36347</p>
<p>Main index | Vector index | Topics index | Keywords index | Graphical index | Full index</p>
<p>© 2003-2026 GRASS Development Team, GRASS 8.5.0 Reference Manual</p>
