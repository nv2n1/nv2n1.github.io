---
title: "t.rast.out.vtk(1)"
name: "t-rast-out-vtk"
section: "1"
letter: "t"
url: "/docs/linux/man/1-t-rast-out-vtk/"
description: "t.rast.out.vtk – Exports space time raster dataset as VTK time series."
---

<p><i></i><b>t.rast.out.vtk</b> - Exports space time raster dataset as VTK time series.</p> <h2>KEYWORDS</h2>
<p>temporal, export, output, raster, VTK, time</p> <h2>SYNOPSIS</h2>
<p>t.rast.out.vtk t.rast.out.vtk --help t.rast.out.vtk [-pcg] input=name directory=string [elevation=name] [where=sql_query] [null=float] [--help] [--verbose] [--quiet] [--ui]</p><h3>Flags:</h3><dl> 
<dt><b>-p</b></dt> 
<dd>Create VTK point data instead of VTK cell data (if no elevation map is given)</dd> 
<dt><b>-c</b></dt> 
<dd>Correct the coordinates to fit the VTK-OpenGL precision</dd> 
<dt><b>-g</b></dt> 
<dd>Export files using the space time dataset granularity for equidistant time between maps, where statement will be ignored</dd> 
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
<dd>Name of the input space time raster dataset</dd> 
<dt><b>directory</b>=<i>string</i> <b>[required]</b></dt> 
<dd>Path to the export directory</dd> 
<dt><b>elevation</b>=<i>name</i></dt> 
<dd>Name of input elevation raster map</dd> 
<dt><b>where</b>=<i>sql_query</i></dt> 
<dd>WHERE conditions of SQL statement without ’where’ keyword used in the temporal GIS framework <br/> Example: start_time &gt; ’2001-01-01 12:30:00’</dd> 
<dt><b>null</b>=<i>float</i></dt> 
<dd>Value to represent no data cell <br/> Default: <i>-99999.99</i></dd>
</dl><h2>DESCRIPTION</h2>
<p><i>t.rast.out.vtk</i> exports all maps registered in a space time raster datasets as VTK legacy files using a numerical numbering scheme. The VTK files can be visualized with any VTK based visualize. Our preferred tool is ParaView. The VTK legacy files are created using <b>r.out.vtk</b>.</p> <h2>EXAMPLE</h2>
<p>In this simple example we create several raster maps with random values and one elevation map. The random value raster maps are registered in a space time raster dataset. All maps of this space time raster dataset are exported using <b>t.rast.out.vtk</b> into the directory <b>/tmp/export</b>. <br/>
</p>
<pre>mkdir /tmp/export
t.rast.out.vtk input=precip_abs directory=/tmp/export/ elevation=elevation
ls -1 /tmp/export
000000_tempmean_monthly.vtk
000001_tempmean_monthly.vtk
000002_tempmean_monthly.vtk
000003_tempmean_monthly.vtk
000004_tempmean_monthly.vtk
000005_tempmean_monthly.vtk
000006_tempmean_monthly.vtk
000007_tempmean_monthly.vtk
000008_tempmean_monthly.vtk
000009_tempmean_monthly.vtk
000010_tempmean_monthly.vtk
000011_tempmean_monthly.vtk
</pre> <h2>SEE ALSO</h2>
<p><i></i> <i>r.out.vtk,</i> <i>ParaView</i> <i></i></p> <h2>AUTHOR</h2>
<p>Sören Gebbert, Thünen Institute of Climate-Smart Agriculture</p> <h2>SOURCE CODE</h2>
<p>Available at: t.rast.out.vtk source code (history)</p>
<p>Latest change: Thursday Dec 18 07:11:47 2025 in commit: cf870a5e49fd2643a55de543467edf5c2e61d640</p>
<p>Main index | Temporal index | Topics index | Keywords index | Graphical index | Full index</p>
<p>© 2003-2026 GRASS Development Team, GRASS 8.5.0 Reference Manual</p>
