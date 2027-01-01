---
title: "r.region(1)"
name: "r-region"
section: "1"
letter: "r"
url: "/docs/linux/man/1-r-region/"
description: "r.region – Sets the boundary definitions for a raster map."
---

<p><i></i><b>r.region</b> - Sets the boundary definitions for a raster map.</p> <h2>KEYWORDS</h2>
<p>raster, metadata, geometry</p> <h2>SYNOPSIS</h2>
<p>r.region r.region --help r.region [-cda] map=name [region=name] [raster=name] [vector=name] [n=value] [s=value] [e=value] [w=value] [align=name] [--help] [--verbose] [--quiet] [--ui]</p><h3>Flags:</h3><dl> 
<dt><b>-c</b></dt> 
<dd>Set from current region</dd> 
<dt><b>-d</b></dt> 
<dd>Set from default region</dd> 
<dt><b>-a</b></dt> 
<dd>Auto-adjustment for lat/lon <br/> Attempt to fix small precision errors in resolution and extents</dd> 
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
<dd>Name of raster map to change</dd> 
<dt><b>region</b>=<i>name</i></dt> 
<dd>Set region from named region</dd> 
<dt><b>raster</b>=<i>name</i></dt> 
<dd>Set region to match this raster map</dd> 
<dt><b>vector</b>=<i>name</i></dt> 
<dd>Name of vector map <br/> Set region to match this vector map</dd> 
<dt><b>n</b>=<i>value</i></dt> 
<dd>Value for the northern edge</dd> 
<dt><b>s</b>=<i>value</i></dt> 
<dd>Value for the southern edge</dd> 
<dt><b>e</b>=<i>value</i></dt> 
<dd>Value for the eastern edge</dd> 
<dt><b>w</b>=<i>value</i></dt> 
<dd>Value for the western edge</dd> 
<dt><b>align</b>=<i>name</i></dt> 
<dd>Raster map to align to</dd>
</dl><h2>DESCRIPTION</h2>
<p>The <i>r.region</i> program allows the user to manage the boundaries of a raster map. These boundaries can be set by the user directly and/or set from a region definition file (stored under the windows directory in the user’s current mapset), a raster or vector map, or a 3dview file.</p>
<p>The <b>align</b> parameter sets the current resolution equal to that of the named raster map, and align the boundaries to a row and column edge in the named map. Alignment only moves the existing boundaries outward to the edges of the next nearest cell in the named raster map -- not to the named map’s edges. To perform the latter function, use the <b>raster=</b><i>name</i> option.</p> <h2>NOTES</h2>
<p>After all updates have been applied, the raster map’s resolution settings are recomputed from the boundaries and the number of rows and columns in the raster map.</p>
<p>The n=<i>value</i> may also be specified as a function of its current value: n=n+<i>value</i> increases the current northing, while n=n-<i>value</i> decreases it. This is also true for s=<i>value</i>, e=<i>value</i>, and w=<i>value</i>.</p> <h2>EXAMPLES</h2>
<p>Assign absolute coordinates to map: <br/>
</p>
<pre>r.region map=mymap n=220750 s=220000 w=638300 e=639000
</pre>
<p>Shift map (using offset, here by +100 map units in the NS direction, -50 in the EW direction): <br/>
</p>
<pre>r.region map=mymap n=n+100 e=e-50 w=w-50 s=s+100
</pre> <h2>SEE ALSO</h2>
<p><i></i> <i>r.support,</i> <i>g.region,</i> <i>v.transform</i> <i></i></p> <h2>AUTHOR</h2>
<p>Glynn Clements <br/> Based upon <i>g.region</i></p> <h2>SOURCE CODE</h2>
<p>Available at: r.region source code (history)</p>
<p>Latest change: Monday Feb 24 16:07:55 2025 in commit: 4ab71fd34113b347c3c86c736cd82ca0f6be1d4b</p>
<p>Main index | Raster index | Topics index | Keywords index | Graphical index | Full index</p>
<p>© 2003-2026 GRASS Development Team, GRASS 8.5.0 Reference Manual</p>
