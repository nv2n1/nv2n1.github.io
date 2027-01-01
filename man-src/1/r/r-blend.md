---
title: "r.blend(1)"
name: "r-blend"
section: "1"
letter: "r"
url: "/docs/linux/man/1-r-blend/"
description: "r.blend – Blends color components of two raster maps by a given ratio."
---

<p><i></i><b>r.blend</b> - Blends color components of two raster maps by a given ratio.</p> <h2>KEYWORDS</h2>
<p>raster, composite</p> <h2>SYNOPSIS</h2>
<p>r.blend r.blend --help r.blend [-c] first=name second=name output=basename [percent=float] [nprocs=integer] [--overwrite] [--help] [--verbose] [--quiet] [--ui]</p><h3>Flags:</h3><dl> 
<dt><b>-c</b></dt> 
<dd>Combine resulting R,G,B layers into single output map</dd> 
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
<dt><b>first</b>=<i>name</i> <b>[required]</b></dt> 
<dd>Name of first raster map for blending</dd> 
<dt><b>second</b>=<i>name</i> <b>[required]</b></dt> 
<dd>Name of second raster map for blending</dd> 
<dt><b>output</b>=<i>basename</i> <b>[required]</b></dt> 
<dd>Basename for red, green and blue output raster maps</dd> 
<dt><b>percent</b>=<i>float</i></dt> 
<dd>Percentage weight of first map for color blending <br/> Options: <i>0-100</i> <br/> Default: <i>50</i></dd> 
<dt><b>nprocs</b>=<i>integer</i></dt> 
<dd>Number of threads for parallel computing <br/> 0: use OpenMP default; &gt;0: use nprocs; &lt;0: use MAX-nprocs <br/> Default: <i>0</i></dd>
</dl><h2>DESCRIPTION</h2>
<p><i>r.blend</i> blends color components of 2 raster maps by a specified percentage of the first map.</p> <h2>EXAMPLE</h2>
<p>Blending the aspect map with the elevation map for a shaded map (North Carolina sample dataset): <br/>
</p>
<pre>g.region raster=elevation
r.relief input=elevation output=relief zscale=10
r.blend -c first=elevation second=relief output=blend percent=75
</pre><p><i>Figure: Elevation blended with shaded relief</i></p> <h2>SEE ALSO</h2>
<p><i></i> <i>d.shade,</i> <i>g.region,</i> <i>r.shade,</i> <i>r.colors,</i> <i>r.his,</i> <i>r.mapcalc,</i> <i>r.rgb,</i> <i>r.support</i> <i></i></p> <h2>AUTHORS</h2>
<p>Unknown: probably CERL <br/> Updated to GRASS 5.7 by Michael Barton, Arizona State University</p> <h2>SOURCE CODE</h2>
<p>Available at: r.blend source code (history)</p>
<p>Latest change: Thursday Nov 06 23:50:00 2025 in commit: f714bf80e54f853796854f03b5c86fd7f5b1cd9d</p>
<p>Main index | Raster index | Topics index | Keywords index | Graphical index | Full index</p>
<p>© 2003-2026 GRASS Development Team, GRASS 8.5.0 Reference Manual</p>
