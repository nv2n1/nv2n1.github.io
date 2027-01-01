---
title: "r3.mkdspf(1)"
name: "r3-mkdspf"
section: "1"
letter: "r"
url: "/docs/linux/man/1-r3-mkdspf/"
description: "r3.mkdspf – Creates a display file from an existing 3D raster map according to specified threshold levels."
---

<p><i></i><b>r3.mkdspf</b> - Creates a display file from an existing 3D raster map according to specified threshold levels.</p> <h2>KEYWORDS</h2>
<p>raster3d, display, voxel</p> <h2>SYNOPSIS</h2>
<p>r3.mkdspf r3.mkdspf --help r3.mkdspf [-qf] input=string dspf=name [levels=float[,float,...]] [min=float] [max=float] [step=float] [tnum=integer] [--overwrite] [--help] [--verbose] [--quiet] [--ui]</p><h3>Flags:</h3><dl> 
<dt><b>-q</b></dt> 
<dd>Suppress progress report &amp; min/max information</dd> 
<dt><b>-f</b></dt> 
<dd>Use flat shading rather than gradient</dd> 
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
<dd>Name of an existing 3D raster map</dd> 
<dt><b>dspf</b>=<i>name</i> <b>[required]</b></dt> 
<dd>Name for output display file</dd> 
<dt><b>levels</b>=<i>float[,</i><i>float</i>,...]</dt> 
<dd>List of thresholds for isosurfaces</dd> 
<dt><b>min</b>=<i>float</i></dt> 
<dd>Minimum isosurface level</dd> 
<dt><b>max</b>=<i>float</i></dt> 
<dd>Maximum isosurface level</dd> 
<dt><b>step</b>=<i>float</i></dt> 
<dd>Positive increment between isosurface levels</dd> 
<dt><b>tnum</b>=<i>integer</i></dt> 
<dd>Number of isosurface threshold levels <br/> Default: <i>7</i></dd>
</dl><h2>DESCRIPTION</h2>
<p>Creates a display file from an existing grid3 file according to specified threshold levels. The display file is a display list of polygons that represent isosurfaces of the data volume. If specific <i>levels</i> are given, additional optional parameters are ignored. <i>Min</i> or <i>max</i> may be used alone or together to specify a sub-range of the data. The <i>step</i> parameter is given precedence over <i>tnum</i>.</p> <h3>Flags:</h3>
<dl> 
<dt><b>-q</b> </dt> 
<dd>Suppress progress report &amp; min/max information</dd> 
<dt><b>-f</b> </dt> 
<dd>Use flat shading rather than gradient</dd>
</dl> <h3>Parameters:</h3>
<dl> 
<dt><b>grid3</b> </dt> 
<dd>Name of an existing 3D raster map</dd> 
<dt><b>dspf</b> </dt> 
<dd>Name of output display file</dd> 
<dt><b>levels</b> </dt> 
<dd>List of thresholds for isosurfaces</dd> 
<dt><b>min</b> </dt> 
<dd>Minimum isosurface level</dd> 
<dt><b>max</b> </dt> 
<dd>Maximum isosurface level</dd> 
<dt><b>step</b> </dt> 
<dd>Positive increment between isosurface levels</dd> 
<dt><b>tnum</b> </dt> 
<dd>Number of isosurface threshold levels <br/> Default: 7</dd>
</dl> <h2>NOTES</h2>
<p>Currently the grid3 file must be in the user’s mapset since the display files being created are specific to particular grid3 files and are contained in directories under them. We should create a mechanism where users may make display files from others’ grid3 files without having to copy them to their mapset.</p> <h2>EXAMPLES</h2>
<p>With grid3 data (<i>phdata</i>) in the range 3-7, we only want to see isosurface values for the range 4-6. Any of these commands will produce the same results: <br/>
</p>
<pre>r3.mkdspf phdata dspf=iso min=4.0 max=6.0 tnum=5
r3.mkdspf phdata dspf=iso levels=4.0,4.5,5.0,5.5,6.0
r3.mkdspf phdata dspf=iso min=4.0 max=6.0 step=0.5
</pre> <h2>AUTHOR</h2>
<p>Bill Brown, bbrown@gis.uiuc.edu</p> <h2>SOURCE CODE</h2>
<p>Available at: r3.mkdspf source code (history)</p>
<p>Latest change: Friday Apr 17 01:04:26 2026 in commit: 32a143358df26b2e518b03c7e0d79541e8d1e5b1</p>
<p>Main index | 3D raster index | Topics index | Keywords index | Graphical index | Full index</p>
<p>© 2003-2026 GRASS Development Team, GRASS 8.5.0 Reference Manual</p>
