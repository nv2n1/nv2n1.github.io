---
title: "r.tile(1)"
name: "r-tile"
section: "1"
letter: "r"
url: "/docs/linux/man/1-r-tile/"
description: "r.tile – Splits a raster map into tiles."
---

<p><i></i><b>r.tile</b> - Splits a raster map into tiles.</p> <h2>KEYWORDS</h2>
<p>raster, tiling</p> <h2>SYNOPSIS</h2>
<p>r.tile r.tile --help r.tile input=name output=string width=integer height=integer [overlap=integer] [--help] [--verbose] [--quiet] [--ui]</p><h3>Flags:</h3><dl> 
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
<dd>Name of input raster map</dd> 
<dt><b>output</b>=<i>string</i> <b>[required]</b></dt> 
<dd>Output base name</dd> 
<dt><b>width</b>=<i>integer</i> <b>[required]</b></dt> 
<dd>Width of tiles (columns)</dd> 
<dt><b>height</b>=<i>integer</i> <b>[required]</b></dt> 
<dd>Height of tiles (rows)</dd> 
<dt><b>overlap</b>=<i>integer</i></dt> 
<dd>Overlap of tiles</dd>
</dl><h2>DESCRIPTION</h2>
<p><i>r.tile</i> retiles an existing raster map with user defined x and y tile size.</p> <h2>NOTES</h2>
<p><i>r.tile</i> generates a separate raster for each tile. This is equivalent to running <i>g.region</i> along with <i>r.resample</i> in a double loop.</p>
<p>The module can be used to split a large raster map into smaller tiles, e.g. for further parallelized analysis on a cluster computing system.</p>
<p>The overlap is defined in rows/columns.</p> <h2>EXAMPLE</h2>
<p>Retiling example for the North Carolina DEM: <br/>
</p>
<pre>g.region raster=elevation -p
# rows:       1350
# cols:       1500
# generating 2 x 2 = 4 tiles (width=1500/2, height=rows/2)
r.tile input=elevation output=elev_tile width=750 height=675
</pre>
<p>creates 4 tiles with the prefix <i>elev_tile</i> (named: elev_tile-000-000, elev_tile-000-001, elev_tile-001-000, ...).</p> <h2>SEE ALSO</h2>
<p><i></i> <i>g.region,</i> <i>r3.retile</i> <i></i></p> <h2>AUTHOR</h2>
<p>Glynn Clements</p> <h2>SOURCE CODE</h2>
<p>Available at: r.tile source code (history)</p>
<p>Latest change: Thursday May 08 20:58:05 2025 in commit: 4144ba81fa125e1549fc52e1cf5feb4fa004be8b</p>
<p>Main index | Raster index | Topics index | Keywords index | Graphical index | Full index</p>
<p>© 2003-2026 GRASS Development Team, GRASS 8.5.0 Reference Manual</p>
