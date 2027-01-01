---
title: "r.buffer.lowmem(1)"
name: "r-buffer-lowmem"
section: "1"
letter: "r"
url: "/docs/linux/man/1-r-buffer-lowmem/"
description: "r.buffer.lowmem – Creates a raster map showing buffer zones surrounding cells that contain non-NULL category values. This is the low-memory alternative to the classic r.buffer module."
---

<p><i></i><b>r.buffer.lowmem</b> - Creates a raster map showing buffer zones surrounding cells that contain non-NULL category values. <br/> This is the low-memory alternative to the classic r.buffer module.</p> <h2>KEYWORDS</h2>
<p>raster, buffer</p> <h2>SYNOPSIS</h2>
<p>r.buffer.lowmem r.buffer.lowmem --help r.buffer.lowmem [-z] input=name output=name distances=float[,float,...] [units=string] [--overwrite] [--help] [--verbose] [--quiet] [--ui]</p><h3>Flags:</h3><dl> 
<dt><b>-z</b></dt> 
<dd>Ignore zero (0) data cells instead of NULL cells</dd> 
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
<dd>Name of input raster map</dd> 
<dt><b>output</b>=<i>name</i> <b>[required]</b></dt> 
<dd>Name for output raster map</dd> 
<dt><b>distances</b>=<i>float[,</i><i>float</i>,...] <b>[required]</b></dt> 
<dd>Distance zone(s)</dd> 
<dt><b>units</b>=<i>string</i></dt> 
<dd>Units of distance <br/> Options: <i>meters, kilometers, feet, miles, nautmiles</i> <br/> Default: <i>meters</i></dd>
</dl><h2>DESCRIPTION</h2>
<p><i>r.buffer.lowmem</i> creates a new raster map showing buffer (a.k.a. &quot;distance&quot; or &quot;proximity&quot;) zones around all cells that contain non-NULL category values in an existing raster map. The distances of buffer zones from cells with non-zero category values are user-chosen.</p>
<p>This is the low-memory alternative to the classic <i>r.buffer</i> module. It is much slower than the classic version, but will run on massive raster maps without using a lot of RAM. If your raster map is larger than 32000x32000 cells on a system with 1 GB of RAM, or larger than 90000x90000 cells on a system with 8 GB of RAM, consider using this module.</p>
<p>For more info see manual of <i>r.buffer</i>.</p> <h2>EXAMPLE</h2>
<p>In the following example, the buffer zones would be (in the default units of meters): 0-100, 101-200, 201-300, 301-400 and 401-500. <br/>
</p>
<pre>r.buffer.lowmem input=roads output=roads.buf distances=100,200,300,400,500
</pre>
<p>Result: <br/>
</p>
<pre>r.category input=roads.buf
      1       distances calculated from these locations
      2       0-100 meters
      3       100-200 meters
      4       200-300 meters
      5       300-400 meters
      6       400-500 meters
</pre> <h2>SEE ALSO</h2>
<p><i></i> <i>g.region,</i> <i>r.buffer,</i> <i>r.cost,</i> <i>r.grow.distance,</i> <i>r.mapcalc,</i> <i>r.reclass,</i> <i>v.buffer</i> <i></i></p> <h2>AUTHORS</h2>
<p>Michael Shapiro, U.S. Army Construction Engineering Research Laboratory <br/> James Westervelt, U.S. Army Construction Engineering Research Laboratory <br/> Low-memory Python version by Glynn Clements</p> <h2>SOURCE CODE</h2>
<p>Available at: r.buffer.lowmem source code (history)</p>
<p>Latest change: Thursday May 22 03:42:15 2025 in commit: 370bcb0490b421ac90b2dbe5766af9512cb08f92</p>
<p>Main index | Raster index | Topics index | Keywords index | Graphical index | Full index</p>
<p>© 2003-2026 GRASS Development Team, GRASS 8.5.0 Reference Manual</p>
