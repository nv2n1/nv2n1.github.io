---
title: "d.to.rast(1)"
name: "d-to-rast"
section: "1"
letter: "d"
url: "/docs/linux/man/1-d-to-rast/"
description: "d.to.rast – Saves the contents of the active display monitor to a raster map."
---

<p><i></i><b>d.to.rast</b> - Saves the contents of the active display monitor to a raster map.</p> <h2>KEYWORDS</h2>
<p>display, export, raster</p> <h2>SYNOPSIS</h2>
<p>d.to.rast d.to.rast --help d.to.rast output=name [--overwrite] [--help] [--verbose] [--quiet] [--ui]</p><h3>Flags:</h3><dl> 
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
<dt><b>output</b>=<i>name</i> <b>[required]</b></dt> 
<dd>Name for output raster map</dd>
</dl><h2>DESCRIPTION</h2>
<p><i>d.to.rast</i> saves the content of the currently selected monitor into a raster map. The active monitor can be selected with <i>d.mon</i>. <i>d.to.rast</i> can be run from GUI Console tab, too. This module is not sensitive to computational region settings.</p> <h2>EXAMPLE</h2>
<p>We combine different raster and vector map layers to create a composite layer which can be draped over elevation in 3D view. First, we add a couple of maps to layer manager: <br/>
</p>
<pre>g.region raster=elevation
d.rast map=elevation
d.rast map=lakes
d.vect map=roadsmajor width=4
d.vect map=roadsmajor width=2 color=yellow
# create a raster map from the display
d.to.rast output=composite
</pre>
<p>Then uncheck all layers except for elevation and switch to 3D view. In Data tab, set color map to the newly created composite map.</p>
<p>Figure: Raster map created by <i>d.to.rast</i> draped over digital elevation model.</p> <h2>SEE ALSO</h2>
<p><i></i> <i>d.out.file,</i> <i>d.erase,</i> <i>d.rast,</i> <i>d.vect,</i> <i>d.mon</i> <i></i></p> <h2>AUTHOR</h2>
<p>Anna Petrasova, NCSU GeoForAll Lab</p> <h2>SOURCE CODE</h2>
<p>Available at: d.to.rast source code (history)</p>
<p>Latest change: Thursday Feb 20 12:48:50 2025 in commit: 1633be4dc57dd1819a0f6ccd8ea4bc2b8bbec864</p>
<p>Main index | Display index | Topics index | Keywords index | Graphical index | Full index</p>
<p>© 2003-2026 GRASS Development Team, GRASS 8.5.0 Reference Manual</p>
