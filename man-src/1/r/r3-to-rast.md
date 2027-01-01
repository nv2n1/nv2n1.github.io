---
title: "r3.to.rast(1)"
name: "r3-to-rast"
section: "1"
letter: "r"
url: "/docs/linux/man/1-r3-to-rast/"
description: "r3.to.rast – Converts 3D raster maps to 2D raster maps"
---

<p><i></i><b>r3.to.rast</b> - Converts 3D raster maps to 2D raster maps</p> <h2>KEYWORDS</h2>
<p>raster3d, conversion, raster, voxel</p> <h2>SYNOPSIS</h2>
<p>r3.to.rast r3.to.rast --help r3.to.rast [-mr] input=string output=string [type=string] [multiply=float] [add=float] [--overwrite] [--help] [--verbose] [--quiet] [--ui]</p><h3>Flags:</h3><dl> 
<dt><b>-m</b></dt> 
<dd>Use 3D raster mask (if exists) with input map</dd> 
<dt><b>-r</b></dt> 
<dd>Use the same resolution as the input 3D raster map for the 2D output maps, independent of the current region settings</dd> 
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
<dt><b>input</b>=<i>string</i> <b>[required]</b></dt> 
<dd>3D raster map(s) to be converted to 2D raster slices</dd> 
<dt><b>output</b>=<i>string</i> <b>[required]</b></dt> 
<dd>Basename for resultant raster slice maps</dd> 
<dt><b>type</b>=<i>string</i></dt> 
<dd>Type of raster map to be created <br/> Storage type for resultant raster map <br/> Options: <i>CELL, FCELL, DCELL</i> <br/> <b>CELL</b>: Integer <br/> <b>FCELL</b>: Single precision floating point <br/> <b>DCELL</b>: Double precision floating point</dd> 
<dt><b>multiply</b>=<i>float</i></dt> 
<dd>Value to multiply the raster values with <br/> Coefficient a in the equation y = ax + b</dd> 
<dt><b>add</b>=<i>float</i></dt> 
<dd>Value to add to the raster values <br/> Coefficient b in the equation y = ax + b</dd>
</dl><h2>DESCRIPTION</h2>
<p>Converts one 3D raster map into several 2D raster maps (depends on depths). If the 2D and 3D region settings are different, the 3D resolution will be adjusted to the 2D resolution (the depths are not touched). The user can force <i>r3.to.rast</i> to use the 2D resolution of the input 3D raster map for the output maps, independently from the current region settings. <br/>
</p>
<table> <tr> <td><i>How r3.to.rast works</i></td> </tr>
</table> <h3>Map type conversions</h3>
<p>Type of resulting 2D raster maps is determined by the type of the input 3D raster, i.e. 3D raster of type DCELL (double) will result in DCELL 2D rasters. A specific type for 2D rasters can be requested using the <b>type</b> option.</p>
<p>The <b>type</b> option is especially advantageous when the 3D raster map stores categories (which need to be stored as floating point numbers) and the 2D raster map should be also categorical, i.e. use integers. The type is set to CELL in this case.</p> <h3>Modifying the values</h3>
<p>The values in the 3D raster map can be modified prior to storing in the 2D raster map. The values can be scaled using the option <b>multiply</b> and a constant value can be added using the option <b>add</b>. The new value is computed using the following equation: <br/>
</p>
<pre>y = ax + b
</pre>
<p>where <i>x</i> is the original value, <i>a</i> is the value of <b>multiply</b> option, <i>b</i> is the value of <b>add</b> option, and <i>y</i> is the new value. When <b>multiply</b> is not provided, the value of <i>a</i> is 1. When <b>add</b> is not provided, the value of <i>b</i> is 0.</p> <h2>NOTES</h2>
<p>Every slice of the 3D raster map is copied to one 2D raster map. The maps are named like <b>output</b><i>_slicenumber</i>. Slices are counted from bottom to the top, so the bottom slice has number 1.</p>
<p>The number of slices is equal to the number of depths.</p>
<p>To round floating point values to integers when using type=CELL, the <b>add</b> option should be set to 0.5.</p> <h2>SEE ALSO</h2>
<p><i></i> <i>r3.cross.rast,</i> <i>r3.out.vtk,</i> <i>r3.out.ascii,</i> <i>g.region</i> <i></i></p> <h2>AUTHORS</h2>
<p>Sören Gebbert <br/> Vaclav Petras, NCSU GeoForAll Lab</p> <h2>SOURCE CODE</h2>
<p>Available at: r3.to.rast source code (history)</p>
<p>Latest change: Saturday Oct 11 04:38:40 2025 in commit: 3dd71f5fab83b72a2db2da959fe075c5b3b52200</p>
<p>Main index | 3D raster index | Topics index | Keywords index | Graphical index | Full index</p>
<p>© 2003-2026 GRASS Development Team, GRASS 8.5.0 Reference Manual</p>
