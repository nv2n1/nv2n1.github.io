---
title: "glgrib-glfw(1)"
name: "glgrib-glfw"
section: "1"
letter: "g"
url: "/docs/linux/man/1-glgrib-glfw/"
description: "glgrib – Display GRIB edition fields using OpenGL"
---

<p>glgrib – Display GRIB edition fields using OpenGL</p> <h2>SYNOPSIS</h2>
<p>Review (use PageUp/PageDown) :</p><pre><code>  $ glgrib share/data/diff/ICMSHFCST+0001</code></pre><p>Single field :</p><pre><code>  $ glgrib share/data/diff/ICMSHFCST+0001%PROFTEMPERATURE
  $ glgrib share/data/ecmwf/ecmf_0_1_0_ml_137_q.grib2</code></pre><p>Diff :</p><pre><code>  $ glgrib --diff  share/data/diff/ICMSHFCST+0001 share/data/diff/ICMSHFCST+0002</code></pre><p>With full options :</p><pre><code>  $ glgrib --field[0].path share/data/ecmwf/ecmf_0_1_0_ml_137_q.grib2 --coast.on</code></pre><p>Use option --help-long to get full help.</p><h2>DESCRIPTION</h2>
<p>glgrib is an application to display fields encoded in GRIB edition 2 using OpenGL.</p>
<p>Features : raster, contour, vector, colorbar, mapscale, coastlines, borders. Lat/lon, lambert, gaussian grid. GLFW backend for interactive display (glgrib-glfw), EGL backend (glgrib-egl) for batch processing without X11 display.</p>
<p>Tested on :</p>
<p>VGA compatible controller: Intel Corporation Xeon E3-1200 v3/4th Gen Core Processor Integrated Graphics Controller (rev 06)</p>
<p>VGA compatible controller: Intel Corporation HD Graphics 530 (rev 06)</p>
<p>VGA compatible controller: Advanced Micro Devices, Inc. [AMD/ATI] Wani [Radeon R5/R6/R7 Graphics] (rev c8)</p>
<p>3D controller: NVIDIA Corporation GV100GL [Tesla V100S PCIe 32GB] (rev a1)</p> <h2>OPTIONS</h2>
<dl> 
<dt>&quot;--border.countries.on&quot;</dt> 
<dd>Type : &quot;BOOLEAN&quot; <p>Default : &quot;TRUE&quot;</p> <p>Description : Display countries</p> </dd> 
<dt>&quot;--border.lines.color&quot;</dt> 
<dd>Type : &quot;COLOR&quot; <p>Default : &quot;#ffffffff&quot;</p> <p>Description : Coastlines color</p> </dd> 
<dt>&quot;--border.lines.format&quot;</dt> 
<dd>Type : &quot;STRING&quot; <p>Default : &quot;gshhg&quot;</p> <p>Description : Input format</p> </dd> 
<dt>&quot;--border.lines.latmax&quot;</dt> 
<dd>Type : &quot;FLOAT&quot; <p>Default : 0</p> <p>Description : Maximum latitude</p> </dd> 
<dt>&quot;--border.lines.latmin&quot;</dt> 
<dd>Type : &quot;FLOAT&quot; <p>Default : 0</p> <p>Description : Minimum latitude</p> </dd> 
<dt>&quot;--border.lines.lonmax&quot;</dt> 
<dd>Type : &quot;FLOAT&quot; <p>Default : 0</p> <p>Description : Maximum longitude</p> </dd> 
<dt>&quot;--border.lines.lonmin&quot;</dt> 
<dd>Type : &quot;FLOAT&quot; <p>Default : 0</p> <p>Description : Minimum longitude</p> </dd> 
<dt>&quot;--border.lines.path&quot;</dt> 
<dd>Type : &quot;STRING&quot; <p>Default : &quot;coastlines/gshhg/WDBII_bin/wdb_borders_f.b&quot;</p> <p>Description : Path to lines file</p> </dd> 
<dt>&quot;--border.lines.scale&quot;</dt> 
<dd>Type : &quot;SCALE&quot; <p>Default : 1.005</p> <p>Description : Coastlines scale</p> </dd> 
<dt>&quot;--border.lines.selector&quot;</dt> 
<dd>Type : &quot;STRING&quot; <p>Default : &quot;&quot;</p> <p>Description : Selector</p> </dd> 
<dt>&quot;--border.lines.visible.on&quot;</dt> 
<dd>Type : &quot;BOOLEAN&quot; <p>Default : &quot;TRUE&quot;</p> <p>Description : Lines are visible</p> </dd> 
<dt>&quot;--border.on&quot;</dt> 
<dd>Type : &quot;BOOLEAN&quot; <p>Default : &quot;FALSE&quot;</p> <p>Description : Display borders</p> </dd> 
<dt>&quot;--border.regions.on&quot;</dt> 
<dd>Type : &quot;BOOLEAN&quot; <p>Default : &quot;FALSE&quot;</p> <p>Description : Display regions</p> </dd> 
<dt>&quot;--border.sea.on&quot;</dt> 
<dd>Type : &quot;BOOLEAN&quot; <p>Default : &quot;FALSE&quot;</p> <p>Description : Display sea borders</p> </dd> 
<dt>&quot;--cities.labels.font.bitmap.path&quot;</dt> 
<dd>Type : &quot;PATH&quot; <p>Default : &quot;fonts/08.bmp&quot;</p> <p>Description : Bitmap path</p> </dd> 
<dt>&quot;--cities.labels.font.bitmap.scale&quot;</dt> 
<dd>Type : &quot;FLOAT&quot; <p>Default : 0.05</p> <p>Description : Bitmap scale</p> </dd> 
<dt>&quot;--cities.labels.font.color.background&quot;</dt> 
<dd>Type : &quot;COLOR&quot; <p>Default : &quot;#00000000&quot;</p> <p>Description : Background color</p> </dd> 
<dt>&quot;--cities.labels.font.color.foreground&quot;</dt> 
<dd>Type : &quot;COLOR&quot; <p>Default : &quot;#ffffffff&quot;</p> <p>Description : Foreground color</p> </dd> 
<dt>&quot;--cities.labels.on&quot;</dt> 
<dd>Type : &quot;BOOLEAN&quot; <p>Default : &quot;FALSE&quot;</p> <p>Description : Enable city names display</p> </dd> 
<dt>&quot;--cities.on&quot;</dt> 
<dd>Type : &quot;BOOLEAN&quot; <p>Default : &quot;FALSE&quot;</p> <p>Description : Display cities</p> </dd> 
<dt>&quot;--cities.points.color&quot;</dt> 
<dd>Type : &quot;COLOR&quot; <p>Default : &quot;#ffffffff&quot;</p> <p>Description : Point color</p> </dd> 
<dt>&quot;--cities.points.palette.colors&quot;</dt> 
<dd>Type : &quot;COLOR-LIST&quot; <p>Default : &quot;&quot;</p> <p>Description : Palette colors</p> </dd> 
<dt>&quot;--cities.points.palette.fixed.on&quot;</dt> 
<dd>Type : &quot;BOOLEAN&quot; <p>Default : &quot;FALSE&quot;</p> <p>Description : Fixed palette</p> </dd> 
<dt>&quot;--cities.points.palette.generate.levels&quot;</dt> 
<dd>Type : &quot;INTEGER&quot; <p>Default : 10</p> <p>Description : Number of values to generate</p> </dd> 
<dt>&quot;--cities.points.palette.generate.on&quot;</dt> 
<dd>Type : &quot;BOOLEAN&quot; <p>Default : &quot;FALSE&quot;</p> <p>Description : Generate values</p> </dd> 
<dt>&quot;--cities.points.palette.linear.on&quot;</dt> 
<dd>Type : &quot;BOOLEAN&quot; <p>Default : &quot;FALSE&quot;</p> <p>Description : Linear colorbar display</p> </dd> 
<dt>&quot;--cities.points.palette.max&quot;</dt> 
<dd>Type : &quot;FLOAT&quot; <p>Default : -3.40282e+38</p> <p>Description : Palette max value</p> </dd> 
<dt>&quot;--cities.points.palette.min&quot;</dt> 
<dd>Type : &quot;FLOAT&quot; <p>Default : 3.40282e+38</p> <p>Description : Palette min value</p> </dd> 
<dt>&quot;--cities.points.palette.name&quot;</dt> 
<dd>Type : &quot;PALETTE-NAME&quot; <p>Default : &quot;none&quot;</p> <p>Description : Palette name</p> </dd> 
<dt>&quot;--cities.points.palette.ncolors&quot;</dt> 
<dd>Type : &quot;INTEGER&quot; <p>Default : 256</p> <p>Description : Number of colors</p> </dd> 
<dt>&quot;--cities.points.palette.offset&quot;</dt> 
<dd>Type : &quot;FLOAT&quot; <p>Default : 0</p> <p>Description : Offset for colorbar figures</p> </dd> 
<dt>&quot;--cities.points.palette.rainbow.direct.on&quot;</dt> 
<dd>Type : &quot;BOOLEAN&quot; <p>Default : &quot;FALSE&quot;</p> <p>Description : Direct/indirect rainbow</p> </dd> 
<dt>&quot;--cities.points.palette.rainbow.on&quot;</dt> 
<dd>Type : &quot;BOOLEAN&quot; <p>Default : &quot;FALSE&quot;</p> <p>Description : Generate rainbow palette</p> </dd> 
<dt>&quot;--cities.points.palette.scale&quot;</dt> 
<dd>Type : &quot;FLOAT&quot; <p>Default : 1</p> <p>Description : Scale for colorbar figures</p> </dd> 
<dt>&quot;--cities.points.palette.values&quot;</dt> 
<dd>Type : &quot;FLOAT-LIST&quot; <p>Default : &quot;&quot;</p> <p>Description : Palette values</p> </dd> 
<dt>&quot;--cities.points.scale&quot;</dt> 
<dd>Type : &quot;SCALE&quot; <p>Default : 1</p> <p>Description : Scale</p> </dd> 
<dt>&quot;--cities.points.size.value&quot;</dt> 
<dd>Type : &quot;FLOAT&quot; <p>Default : 1</p> <p>Description : Point size</p> </dd> 
<dt>&quot;--cities.points.size.variable.on&quot;</dt> 
<dd>Type : &quot;BOOLEAN&quot; <p>Default : &quot;FALSE&quot;</p> <p>Description : Enable variable point size</p> </dd> 
<dt>&quot;--cities.points.visible.on&quot;</dt> 
<dd>Type : &quot;BOOLEAN&quot; <p>Default : &quot;TRUE&quot;</p> <p>Description : Points are visible</p> </dd> 
<dt>&quot;--coast.lakes.on&quot;</dt> 
<dd>Type : &quot;BOOLEAN&quot; <p>Default : &quot;FALSE&quot;</p> <p>Description : Display lakes coastlines</p> </dd> 
<dt>&quot;--coast.lines.color&quot;</dt> 
<dd>Type : &quot;COLOR&quot; <p>Default : &quot;#ffffffff&quot;</p> <p>Description : Coastlines color</p> </dd> 
<dt>&quot;--coast.lines.format&quot;</dt> 
<dd>Type : &quot;STRING&quot; <p>Default : &quot;gshhg&quot;</p> <p>Description : Input format</p> </dd> 
<dt>&quot;--coast.lines.latmax&quot;</dt> 
<dd>Type : &quot;FLOAT&quot; <p>Default : 0</p> <p>Description : Maximum latitude</p> </dd> 
<dt>&quot;--coast.lines.latmin&quot;</dt> 
<dd>Type : &quot;FLOAT&quot; <p>Default : 0</p> <p>Description : Minimum latitude</p> </dd> 
<dt>&quot;--coast.lines.lonmax&quot;</dt> 
<dd>Type : &quot;FLOAT&quot; <p>Default : 0</p> <p>Description : Maximum longitude</p> </dd> 
<dt>&quot;--coast.lines.lonmin&quot;</dt> 
<dd>Type : &quot;FLOAT&quot; <p>Default : 0</p> <p>Description : Minimum longitude</p> </dd> 
<dt>&quot;--coast.lines.path&quot;</dt> 
<dd>Type : &quot;STRING&quot; <p>Default : &quot;coastlines/gshhg/GSHHS_bin/gshhs_h.b&quot;</p> <p>Description : Path to lines file</p> </dd> 
<dt>&quot;--coast.lines.scale&quot;</dt> 
<dd>Type : &quot;SCALE&quot; <p>Default : 1.005</p> <p>Description : Coastlines scale</p> </dd> 
<dt>&quot;--coast.lines.selector&quot;</dt> 
<dd>Type : &quot;STRING&quot; <p>Default : &quot;&quot;</p> <p>Description : Selector</p> </dd> 
<dt>&quot;--coast.lines.visible.on&quot;</dt> 
<dd>Type : &quot;BOOLEAN&quot; <p>Default : &quot;TRUE&quot;</p> <p>Description : Lines are visible</p> </dd> 
<dt>&quot;--coast.on&quot;</dt> 
<dd>Type : &quot;BOOLEAN&quot; <p>Default : &quot;FALSE&quot;</p> <p>Description : Display coastlines</p> </dd> 
<dt>&quot;--colorbar.font.bitmap.path&quot;</dt> 
<dd>Type : &quot;PATH&quot; <p>Default : &quot;fonts/16.bmp&quot;</p> <p>Description : Bitmap path</p> </dd> 
<dt>&quot;--colorbar.font.bitmap.scale&quot;</dt> 
<dd>Type : &quot;FLOAT&quot; <p>Default : 0.02</p> <p>Description : Bitmap scale</p> </dd> 
<dt>&quot;--colorbar.font.color.background&quot;</dt> 
<dd>Type : &quot;COLOR&quot; <p>Default : &quot;#00000000&quot;</p> <p>Description : Background color</p> </dd> 
<dt>&quot;--colorbar.font.color.foreground&quot;</dt> 
<dd>Type : &quot;COLOR&quot; <p>Default : &quot;#ffffffff&quot;</p> <p>Description : Foreground color</p> </dd> 
<dt>&quot;--colorbar.format&quot;</dt> 
<dd>Type : &quot;STRING&quot; <p>Default : &quot;%6.4g&quot;</p> <p>Description : Format (sprintf) use to display numbers</p> </dd> 
<dt>&quot;--colorbar.levels.number&quot;</dt> 
<dd>Type : &quot;INTEGER&quot; <p>Default : 11</p> <p>Description : Colorbar number of levels</p> </dd> 
<dt>&quot;--colorbar.levels.values&quot;</dt> 
<dd>Type : &quot;FLOAT-LIST&quot; <p>Default : &quot;&quot;</p> <p>Description : Colorbar level values</p> </dd> 
<dt>&quot;--colorbar.on&quot;</dt> 
<dd>Type : &quot;BOOLEAN&quot; <p>Default : &quot;FALSE&quot;</p> <p>Description : Activate colorbar</p> </dd> 
<dt>&quot;--colorbar.position.xmax&quot;</dt> 
<dd>Type : &quot;FLOAT&quot; <p>Default : 0.18</p> <p>Description : Colorbar xmax</p> </dd> 
<dt>&quot;--colorbar.position.xmin&quot;</dt> 
<dd>Type : &quot;FLOAT&quot; <p>Default : 0.08</p> <p>Description : Colorbar xmin</p> </dd> 
<dt>&quot;--colorbar.position.ymax&quot;</dt> 
<dd>Type : &quot;FLOAT&quot; <p>Default : 0.95</p> <p>Description : Colorbar ymax</p> </dd> 
<dt>&quot;--colorbar.position.ymin&quot;</dt> 
<dd>Type : &quot;FLOAT&quot; <p>Default : 0.05</p> <p>Description : Colorbar ymin</p> </dd> 
<dt>&quot;--departements.lines.color&quot;</dt> 
<dd>Type : &quot;COLOR&quot; <p>Default : &quot;#ffffffff&quot;</p> <p>Description : Coastlines color</p> </dd> 
<dt>&quot;--departements.lines.format&quot;</dt> 
<dd>Type : &quot;STRING&quot; <p>Default : &quot;shapeline&quot;</p> <p>Description : Input format</p> </dd> 
<dt>&quot;--departements.lines.latmax&quot;</dt> 
<dd>Type : &quot;FLOAT&quot; <p>Default : 0</p> <p>Description : Maximum latitude</p> </dd> 
<dt>&quot;--departements.lines.latmin&quot;</dt> 
<dd>Type : &quot;FLOAT&quot; <p>Default : 0</p> <p>Description : Minimum latitude</p> </dd> 
<dt>&quot;--departements.lines.lonmax&quot;</dt> 
<dd>Type : &quot;FLOAT&quot; <p>Default : 0</p> <p>Description : Maximum longitude</p> </dd> 
<dt>&quot;--departements.lines.lonmin&quot;</dt> 
<dd>Type : &quot;FLOAT&quot; <p>Default : 0</p> <p>Description : Minimum longitude</p> </dd> 
<dt>&quot;--departements.lines.path&quot;</dt> 
<dd>Type : &quot;STRING&quot; <p>Default : &quot;coastlines/departements/departements-20180101.shp&quot;</p> <p>Description : Path to lines file</p> </dd> 
<dt>&quot;--departements.lines.scale&quot;</dt> 
<dd>Type : &quot;SCALE&quot; <p>Default : 1.005</p> <p>Description : Coastlines scale</p> </dd> 
<dt>&quot;--departements.lines.selector&quot;</dt> 
<dd>Type : &quot;STRING&quot; <p>Default : &quot;&quot;</p> <p>Description : Selector</p> </dd> 
<dt>&quot;--departements.lines.visible.on&quot;</dt> 
<dd>Type : &quot;BOOLEAN&quot; <p>Default : &quot;TRUE&quot;</p> <p>Description : Lines are visible</p> </dd> 
<dt>&quot;--departements.on&quot;</dt> 
<dd>Type : &quot;BOOLEAN&quot; <p>Default : &quot;FALSE&quot;</p> <p>Description : Display departements</p> </dd> 
<dt>&quot;--diff.on&quot;</dt> 
<dd>Type : &quot;BOOLEAN&quot; <p>Default : &quot;FALSE&quot;</p> <p>Description : Enable difference mode</p> </dd> 
<dt>&quot;--diff.path&quot;</dt> 
<dd>Type : &quot;STRING-LIST&quot; <p>Default : &quot;&quot;</p> <p>Description : Files to show in diff mode</p> </dd> 
<dt>&quot;--field[0].contour.labels.distmin&quot;</dt> 
<dd>Type : &quot;FLOAT&quot; <p>Default : 3</p> <p>Description : Minimal length in degrees for labelled lines</p> </dd> 
<dt>&quot;--field[0].contour.labels.font.bitmap.path&quot;</dt> 
<dd>Type : &quot;PATH&quot; <p>Default : &quot;fonts/08.bmp&quot;</p> <p>Description : Bitmap path</p> </dd> 
<dt>&quot;--field[0].contour.labels.font.bitmap.scale&quot;</dt> 
<dd>Type : &quot;FLOAT&quot; <p>Default : 0.05</p> <p>Description : Bitmap scale</p> </dd> 
<dt>&quot;--field[0].contour.labels.font.color.background&quot;</dt> 
<dd>Type : &quot;COLOR&quot; <p>Default : &quot;#00000000&quot;</p> <p>Description : Background color</p> </dd> 
<dt>&quot;--field[0].contour.labels.font.color.foreground&quot;</dt> 
<dd>Type : &quot;COLOR&quot; <p>Default : &quot;#ffffffff&quot;</p> <p>Description : Foreground color</p> </dd> 
<dt>&quot;--field[0].contour.labels.format&quot;</dt> 
<dd>Type : &quot;STRING&quot; <p>Default : &quot;%12.2f&quot;</p> <p>Description : Format to print labels</p> </dd> 
<dt>&quot;--field[0].contour.labels.on&quot;</dt> 
<dd>Type : &quot;BOOLEAN&quot; <p>Default : &quot;FALSE&quot;</p> <p>Description : Enable labels</p> </dd> 
<dt>&quot;--field[0].contour.lengths&quot;</dt> 
<dd>Type : &quot;FLOAT-LIST&quot; <p>Default : &quot;&quot;</p> <p>Description : List of dash lengths</p> </dd> 
<dt>&quot;--field[0].contour.levels&quot;</dt> 
<dd>Type : &quot;FLOAT-LIST&quot; <p>Default : &quot;&quot;</p> <p>Description : List of levels</p> </dd> 
<dt>&quot;--field[0].contour.max&quot;</dt> 
<dd>Type : &quot;FLOAT&quot; <p>Default : -3.40282e+38</p> <p>Description : Max level</p> </dd> 
<dt>&quot;--field[0].contour.min&quot;</dt> 
<dd>Type : &quot;FLOAT&quot; <p>Default : 3.40282e+38</p> <p>Description : Min level</p> </dd> 
<dt>&quot;--field[0].contour.number&quot;</dt> 
<dd>Type : &quot;INTEGER&quot; <p>Default : 10</p> <p>Description : Number of levels</p> </dd> 
<dt>&quot;--field[0].contour.patterns&quot;</dt> 
<dd>Type : &quot;STRING-LIST&quot; <p>Default : &quot;&quot;</p> <p>Description : List of dash patterns</p> </dd> 
<dt>&quot;--field[0].contour.widths&quot;</dt> 
<dd>Type : &quot;FLOAT-LIST&quot; <p>Default : &quot;&quot;</p> <p>Description : List of widths</p> </dd> 
<dt>&quot;--field[0].diff.on&quot;</dt> 
<dd>Type : &quot;BOOLEAN&quot; <p>Default : &quot;FALSE&quot;</p> <p>Description : Show field difference</p> </dd> 
<dt>&quot;--field[0].fatal.on&quot;</dt> 
<dd>Type : &quot;BOOLEAN&quot; <p>Default : &quot;FALSE&quot;</p> <p>Description : Fatal error if field fails to be created</p> </dd> 
<dt>&quot;--field[0].geometry.check.on&quot;</dt> 
<dd>Type : &quot;BOOLEAN&quot; <p>Default : &quot;FALSE&quot;</p> <p>Description : Check geometry</p> </dd> 
<dt>&quot;--field[0].geometry.frame.color1&quot;</dt> 
<dd>Type : &quot;COLOR&quot; <p>Default : &quot;#ffffffff&quot;</p> <p>Description : First frame color</p> </dd> 
<dt>&quot;--field[0].geometry.frame.color2&quot;</dt> 
<dd>Type : &quot;COLOR&quot; <p>Default : &quot;#505050ff&quot;</p> <p>Description : Second frame color</p> </dd> 
<dt>&quot;--field[0].geometry.frame.dlat&quot;</dt> 
<dd>Type : &quot;FLOAT&quot; <p>Default : 10</p> <p>Description : Latitude interval</p> </dd> 
<dt>&quot;--field[0].geometry.frame.dlon&quot;</dt> 
<dd>Type : &quot;FLOAT&quot; <p>Default : 10</p> <p>Description : Longitude interval</p> </dd> 
<dt>&quot;--field[0].geometry.frame.on&quot;</dt> 
<dd>Type : &quot;BOOLEAN&quot; <p>Default : &quot;FALSE&quot;</p> <p>Description : Draw frame around domain</p> </dd> 
<dt>&quot;--field[0].geometry.frame.width&quot;</dt> 
<dd>Type : &quot;FLOAT&quot; <p>Default : 0</p> <p>Description : Frame width</p> </dd> 
<dt>&quot;--field[0].geometry.gaussian.apply_norm_scale.on&quot;</dt> 
<dd>Type : &quot;BOOLEAN&quot; <p>Default : &quot;TRUE&quot;</p> <p>Description : Apply norm scaling</p> </dd> 
<dt>&quot;--field[0].geometry.gaussian.fit.on&quot;</dt> 
<dd>Type : &quot;BOOLEAN&quot; <p>Default : &quot;FALSE&quot;</p> <p>Description : Fit Gaussian latitude retrieval</p> </dd> 
<dt>&quot;--field[0].geometry.gencoords.on&quot;</dt> 
<dd>Type : &quot;BOOLEAN&quot; <p>Default : &quot;FALSE&quot;</p> <p>Description : Generate coordinates on GPU when possible</p> </dd> 
<dt>&quot;--field[0].geometry.height.on&quot;</dt> 
<dd>Type : &quot;BOOLEAN&quot; <p>Default : &quot;FALSE&quot;</p> <p>Description : Enable height</p> </dd> 
<dt>&quot;--field[0].geometry.height.path&quot;</dt> 
<dd>Type : &quot;FIELD-REF&quot; <p>Default : &quot;&quot;</p> <p>Description : Height field path</p> </dd> 
<dt>&quot;--field[0].geometry.height.scale&quot;</dt> 
<dd>Type : &quot;FLOAT&quot; <p>Default : 0.05</p> <p>Description : Scale to apply to height field</p> </dd> 
<dt>&quot;--field[0].geometry.subgrid.on&quot;</dt> 
<dd>Type : &quot;BOOLEAN&quot; <p>Default : &quot;FALSE&quot;</p> <p>Description : Create subgrid</p> </dd> 
<dt>&quot;--field[0].geometry.triangle_strip.on&quot;</dt> 
<dd>Type : &quot;BOOLEAN&quot; <p>Default : &quot;TRUE&quot;</p> <p>Description : Enable use of triangle strip</p> </dd> 
<dt>&quot;--field[0].hilo.font.bitmap.path&quot;</dt> 
<dd>Type : &quot;PATH&quot; <p>Default : &quot;fonts/08.bmp&quot;</p> <p>Description : Bitmap path</p> </dd> 
<dt>&quot;--field[0].hilo.font.bitmap.scale&quot;</dt> 
<dd>Type : &quot;FLOAT&quot; <p>Default : 0.05</p> <p>Description : Bitmap scale</p> </dd> 
<dt>&quot;--field[0].hilo.font.color.background&quot;</dt> 
<dd>Type : &quot;COLOR&quot; <p>Default : &quot;#00000000&quot;</p> <p>Description : Background color</p> </dd> 
<dt>&quot;--field[0].hilo.font.color.foreground&quot;</dt> 
<dd>Type : &quot;COLOR&quot; <p>Default : &quot;#ffffffff&quot;</p> <p>Description : Foreground color</p> </dd> 
<dt>&quot;--field[0].hilo.on&quot;</dt> 
<dd>Type : &quot;BOOLEAN&quot; <p>Default : &quot;FALSE&quot;</p> <p>Description : Display low &amp; high</p> </dd> 
<dt>&quot;--field[0].hilo.radius&quot;</dt> 
<dd>Type : &quot;FLOAT&quot; <p>Default : 10</p> <p>Description : High/low radius in degrees</p> </dd> 
<dt>&quot;--field[0].isofill.levels&quot;</dt> 
<dd>Type : &quot;FLOAT-LIST&quot; <p>Default : &quot;&quot;</p> <p>Description : List of levels</p> </dd> 
<dt>&quot;--field[0].isofill.max&quot;</dt> 
<dd>Type : &quot;FLOAT&quot; <p>Default : -3.40282e+38</p> <p>Description : Max level</p> </dd> 
<dt>&quot;--field[0].isofill.min&quot;</dt> 
<dd>Type : &quot;FLOAT&quot; <p>Default : 3.40282e+38</p> <p>Description : Min level</p> </dd> 
<dt>&quot;--field[0].isofill.number&quot;</dt> 
<dd>Type : &quot;INTEGER&quot; <p>Default : 10</p> <p>Description : Number of levels</p> </dd> 
<dt>&quot;--field[0].mpiview.on&quot;</dt> 
<dd>Type : &quot;BOOLEAN&quot; <p>Default : &quot;FALSE&quot;</p> <p>Description : Enable MPI view</p> </dd> 
<dt>&quot;--field[0].mpiview.path&quot;</dt> 
<dd>Type : &quot;FIELD-REF&quot; <p>Default : &quot;&quot;</p> <p>Description : Path to MPI distribution field</p> </dd> 
<dt>&quot;--field[0].mpiview.scale&quot;</dt> 
<dd>Type : &quot;FLOAT&quot; <p>Default : 0.1</p> <p>Description : Displacement scale</p> </dd> 
<dt>&quot;--field[0].no_value_pointer.on&quot;</dt> 
<dd>Type : &quot;BOOLEAN&quot; <p>Default : &quot;FALSE&quot;</p> <p>Description : Do not keep field values in memory</p> </dd> 
<dt>&quot;--field[0].palette.colors&quot;</dt> 
<dd>Type : &quot;COLOR-LIST&quot; <p>Default : &quot;&quot;</p> <p>Description : Palette colors</p> </dd> 
<dt>&quot;--field[0].palette.fixed.on&quot;</dt> 
<dd>Type : &quot;BOOLEAN&quot; <p>Default : &quot;FALSE&quot;</p> <p>Description : Fixed palette</p> </dd> 
<dt>&quot;--field[0].palette.generate.levels&quot;</dt> 
<dd>Type : &quot;INTEGER&quot; <p>Default : 10</p> <p>Description : Number of values to generate</p> </dd> 
<dt>&quot;--field[0].palette.generate.on&quot;</dt> 
<dd>Type : &quot;BOOLEAN&quot; <p>Default : &quot;FALSE&quot;</p> <p>Description : Generate values</p> </dd> 
<dt>&quot;--field[0].palette.linear.on&quot;</dt> 
<dd>Type : &quot;BOOLEAN&quot; <p>Default : &quot;FALSE&quot;</p> <p>Description : Linear colorbar display</p> </dd> 
<dt>&quot;--field[0].palette.max&quot;</dt> 
<dd>Type : &quot;FLOAT&quot; <p>Default : -3.40282e+38</p> <p>Description : Palette max value</p> </dd> 
<dt>&quot;--field[0].palette.min&quot;</dt> 
<dd>Type : &quot;FLOAT&quot; <p>Default : 3.40282e+38</p> <p>Description : Palette min value</p> </dd> 
<dt>&quot;--field[0].palette.name&quot;</dt> 
<dd>Type : &quot;PALETTE-NAME&quot; <p>Default : &quot;default&quot;</p> <p>Description : Palette name</p> </dd> 
<dt>&quot;--field[0].palette.ncolors&quot;</dt> 
<dd>Type : &quot;INTEGER&quot; <p>Default : 256</p> <p>Description : Number of colors</p> </dd> 
<dt>&quot;--field[0].palette.offset&quot;</dt> 
<dd>Type : &quot;FLOAT&quot; <p>Default : 0</p> <p>Description : Offset for colorbar figures</p> </dd> 
<dt>&quot;--field[0].palette.rainbow.direct.on&quot;</dt> 
<dd>Type : &quot;BOOLEAN&quot; <p>Default : &quot;FALSE&quot;</p> <p>Description : Direct/indirect rainbow</p> </dd> 
<dt>&quot;--field[0].palette.rainbow.on&quot;</dt> 
<dd>Type : &quot;BOOLEAN&quot; <p>Default : &quot;FALSE&quot;</p> <p>Description : Generate rainbow palette</p> </dd> 
<dt>&quot;--field[0].palette.scale&quot;</dt> 
<dd>Type : &quot;FLOAT&quot; <p>Default : 1</p> <p>Description : Scale for colorbar figures</p> </dd> 
<dt>&quot;--field[0].palette.values&quot;</dt> 
<dd>Type : &quot;FLOAT-LIST&quot; <p>Default : &quot;&quot;</p> <p>Description : Palette values</p> </dd> 
<dt>&quot;--field[0].path&quot;</dt> 
<dd>Type : &quot;FIELD-REF-LIST&quot; <p>Default : &quot;&quot;</p> <p>Description : List of GRIB files</p> </dd> 
<dt>&quot;--field[0].scalar.discrete.integer.on&quot;</dt> 
<dd>Type : &quot;BOOLEAN&quot; <p>Default : &quot;FALSE&quot;</p> <p>Description : Values are integers</p> </dd> 
<dt>&quot;--field[0].scalar.discrete.missing_color&quot;</dt> 
<dd>Type : &quot;COLOR&quot; <p>Default : &quot;#00000000&quot;</p> <p>Description : Color for missing values</p> </dd> 
<dt>&quot;--field[0].scalar.discrete.on&quot;</dt> 
<dd>Type : &quot;BOOLEAN&quot; <p>Default : &quot;FALSE&quot;</p> <p>Description : Plot as a discrete field</p> </dd> 
<dt>&quot;--field[0].scalar.light.reverse.b&quot;</dt> 
<dd>Type : &quot;FLOAT&quot; <p>Default : 0.2</p> <p>Description : Reverse light coefficient</p> </dd> 
<dt>&quot;--field[0].scalar.light.reverse.c&quot;</dt> 
<dd>Type : &quot;FLOAT&quot; <p>Default : 15</p> <p>Description : Reverse light coefficient</p> </dd> 
<dt>&quot;--field[0].scalar.light.reverse.on&quot;</dt> 
<dd>Type : &quot;BOOLEAN&quot; <p>Default : &quot;FALSE&quot;</p> <p>Description : Reverse light</p> </dd> 
<dt>&quot;--field[0].scalar.pack.bits&quot;</dt> 
<dd>Type : &quot;INTEGER&quot; <p>Default : 8</p> <p>Description : Number of bytes used to pack field</p> </dd> 
<dt>&quot;--field[0].scalar.points.on&quot;</dt> 
<dd>Type : &quot;BOOLEAN&quot; <p>Default : &quot;FALSE&quot;</p> <p>Description : Display field as points</p> </dd> 
<dt>&quot;--field[0].scalar.points.size.factor.on&quot;</dt> 
<dd>Type : &quot;BOOLEAN&quot; <p>Default : &quot;TRUE&quot;</p> <p>Description : Apply scale factor to point size</p> </dd> 
<dt>&quot;--field[0].scalar.points.size.value&quot;</dt> 
<dd>Type : &quot;FLOAT&quot; <p>Default : 1</p> <p>Description : Field point size</p> </dd> 
<dt>&quot;--field[0].scalar.points.size.variable.on&quot;</dt> 
<dd>Type : &quot;BOOLEAN&quot; <p>Default : &quot;FALSE&quot;</p> <p>Description : Variable field point size</p> </dd> 
<dt>&quot;--field[0].scalar.smooth.on&quot;</dt> 
<dd>Type : &quot;BOOLEAN&quot; <p>Default : &quot;FALSE&quot;</p> <p>Description : Smooth scalar fields</p> </dd> 
<dt>&quot;--field[0].scalar.widen.merge.on&quot;</dt> 
<dd>Type : &quot;BOOLEAN&quot; <p>Default : &quot;FALSE&quot;</p> <p>Description : Merge other regions</p> </dd> 
<dt>&quot;--field[0].scalar.widen.merge.value&quot;</dt> 
<dd>Type : &quot;FLOAT&quot; <p>Default : 3.40282e+38</p> <p>Description : Merge value</p> </dd> 
<dt>&quot;--field[0].scalar.widen.on&quot;</dt> 
<dd>Type : &quot;BOOLEAN&quot; <p>Default : &quot;FALSE&quot;</p> <p>Description : Enable region widening</p> </dd> 
<dt>&quot;--field[0].scalar.widen.radius&quot;</dt> 
<dd>Type : &quot;INTEGER-LIST&quot; <p>Default : 0 </p> <p>Description : Radius for regions</p> </dd> 
<dt>&quot;--field[0].scalar.widen.values&quot;</dt> 
<dd>Type : &quot;FLOAT-LIST&quot; <p>Default : 0 </p> <p>Description : Values for regions</p> </dd> 
<dt>&quot;--field[0].scalar.wireframe.on&quot;</dt> 
<dd>Type : &quot;BOOLEAN&quot; <p>Default : &quot;FALSE&quot;</p> <p>Description : Display field as wireframe</p> </dd> 
<dt>&quot;--field[0].scale&quot;</dt> 
<dd>Type : &quot;SCALE&quot; <p>Default : 1</p> <p>Description : Scales to be applied to fields</p> </dd> 
<dt>&quot;--field[0].stream.density&quot;</dt> 
<dd>Type : &quot;FLOAT&quot; <p>Default : 1</p> <p>Description : Stream lines density</p> </dd> 
<dt>&quot;--field[0].stream.motion.nwaves&quot;</dt> 
<dd>Type : &quot;FLOAT&quot; <p>Default : 10</p> <p>Description : Number of waves over 1000km</p> </dd> 
<dt>&quot;--field[0].stream.motion.on&quot;</dt> 
<dd>Type : &quot;BOOLEAN&quot; <p>Default : &quot;FALSE&quot;</p> <p>Description : Enable stream lines motion</p> </dd> 
<dt>&quot;--field[0].stream.motion.timeaccel&quot;</dt> 
<dd>Type : &quot;FLOAT&quot; <p>Default : 10000</p> <p>Description : Time acceleration</p> </dd> 
<dt>&quot;--field[0].stream.width&quot;</dt> 
<dd>Type : &quot;FLOAT&quot; <p>Default : 0</p> <p>Description : Stream lines width</p> </dd> 
<dt>&quot;--field[0].type&quot;</dt> 
<dd>Type : &quot;FIELD-TYPE&quot; <p>Default : &quot;SCALAR&quot;</p> <p>Description : Field type : SCALAR VECTOR STREAM CONTOUR</p> </dd> 
<dt>&quot;--field[0].user_pref.on&quot;</dt> 
<dd>Type : &quot;BOOLEAN&quot; <p>Default : &quot;TRUE&quot;</p> <p>Description : Lookup field settings in database</p> </dd> 
<dt>&quot;--field[0].vector.arrow.color&quot;</dt> 
<dd>Type : &quot;COLOR&quot; <p>Default : &quot;#ffffffff&quot;</p> <p>Description : Color for arrows</p> </dd> 
<dt>&quot;--field[0].vector.arrow.fill.on&quot;</dt> 
<dd>Type : &quot;BOOLEAN&quot; <p>Default : &quot;FALSE&quot;</p> <p>Description : Fill arrow</p> </dd> 
<dt>&quot;--field[0].vector.arrow.fixed.on&quot;</dt> 
<dd>Type : &quot;BOOLEAN&quot; <p>Default : &quot;FALSE&quot;</p> <p>Description : Fixed sized arrow</p> </dd> 
<dt>&quot;--field[0].vector.arrow.head_size&quot;</dt> 
<dd>Type : &quot;FLOAT&quot; <p>Default : 0.1</p> <p>Description : Vector head size</p> </dd> 
<dt>&quot;--field[0].vector.arrow.kind&quot;</dt> 
<dd>Type : &quot;INTEGER&quot; <p>Default : 0</p> <p>Description : Arrow kind</p> </dd> 
<dt>&quot;--field[0].vector.arrow.min&quot;</dt> 
<dd>Type : &quot;FLOAT&quot; <p>Default : 0</p> <p>Description : Vector min value</p> </dd> 
<dt>&quot;--field[0].vector.arrow.on&quot;</dt> 
<dd>Type : &quot;BOOLEAN&quot; <p>Default : &quot;TRUE&quot;</p> <p>Description : Show arrows</p> </dd> 
<dt>&quot;--field[0].vector.barb.angle&quot;</dt> 
<dd>Type : &quot;FLOAT&quot; <p>Default : 60</p> <p>Description : Barbs angle</p> </dd> 
<dt>&quot;--field[0].vector.barb.circle.level&quot;</dt> 
<dd>Type : &quot;FLOAT&quot; <p>Default : 1</p> <p>Description : Value under which we draw a circle</p> </dd> 
<dt>&quot;--field[0].vector.barb.color&quot;</dt> 
<dd>Type : &quot;COLOR&quot; <p>Default : &quot;#ffffffff&quot;</p> <p>Description : Barbs color</p> </dd> 
<dt>&quot;--field[0].vector.barb.dleng&quot;</dt> 
<dd>Type : &quot;FLOAT&quot; <p>Default : 0.1</p> <p>Description : Barbs length</p> </dd> 
<dt>&quot;--field[0].vector.barb.length&quot;</dt> 
<dd>Type : &quot;FLOAT&quot; <p>Default : 0.25</p> <p>Description : Barbs length</p> </dd> 
<dt>&quot;--field[0].vector.barb.levels&quot;</dt> 
<dd>Type : &quot;FLOAT-LIST&quot; <p>Default : &quot;0 5 10 15 20 25 &quot;</p> <p>Description : Barbs levels</p> </dd> 
<dt>&quot;--field[0].vector.barb.on&quot;</dt> 
<dd>Type : &quot;BOOLEAN&quot; <p>Default : &quot;FALSE&quot;</p> <p>Description : Enable barbs</p> </dd> 
<dt>&quot;--field[0].vector.barb.pennant.levels&quot;</dt> 
<dd>Type : &quot;FLOAT-LIST&quot; <p>Default : &quot;0 25 50 75 &quot;</p> <p>Description : Pennants levels</p> </dd> 
<dt>&quot;--field[0].vector.density&quot;</dt> 
<dd>Type : &quot;FLOAT&quot; <p>Default : 50</p> <p>Description : Vector density</p> </dd> 
<dt>&quot;--field[0].vector.norm.on&quot;</dt> 
<dd>Type : &quot;BOOLEAN&quot; <p>Default : &quot;TRUE&quot;</p> <p>Description : Show norm field</p> </dd> 
<dt>&quot;--field[0].vector.scale&quot;</dt> 
<dd>Type : &quot;FLOAT&quot; <p>Default : 1</p> <p>Description : Vector scale</p> </dd> 
<dt>&quot;--field[0].visible.on&quot;</dt> 
<dd>Type : &quot;BOOLEAN&quot; <p>Default : &quot;TRUE&quot;</p> <p>Description : Field is visible</p> </dd> 
<dt>&quot;--geopoints.lat&quot;</dt> 
<dd>Type : &quot;STRING&quot; <p>Default : &quot;&quot;</p> <p>Description : Latitude field name</p> </dd> 
<dt>&quot;--geopoints.lon&quot;</dt> 
<dd>Type : &quot;STRING&quot; <p>Default : &quot;&quot;</p> <p>Description : Longitude field name</p> </dd> 
<dt>&quot;--geopoints.on&quot;</dt> 
<dd>Type : &quot;BOOLEAN&quot; <p>Default : &quot;FALSE&quot;</p> <p>Description : Display geopoints</p> </dd> 
<dt>&quot;--geopoints.path&quot;</dt> 
<dd>Type : &quot;PATH&quot; <p>Default : &quot;&quot;</p> <p>Description : Path</p> </dd> 
<dt>&quot;--geopoints.points.color&quot;</dt> 
<dd>Type : &quot;COLOR&quot; <p>Default : &quot;#ffffffff&quot;</p> <p>Description : Point color</p> </dd> 
<dt>&quot;--geopoints.points.palette.colors&quot;</dt> 
<dd>Type : &quot;COLOR-LIST&quot; <p>Default : &quot;&quot;</p> <p>Description : Palette colors</p> </dd> 
<dt>&quot;--geopoints.points.palette.fixed.on&quot;</dt> 
<dd>Type : &quot;BOOLEAN&quot; <p>Default : &quot;FALSE&quot;</p> <p>Description : Fixed palette</p> </dd> 
<dt>&quot;--geopoints.points.palette.generate.levels&quot;</dt> 
<dd>Type : &quot;INTEGER&quot; <p>Default : 10</p> <p>Description : Number of values to generate</p> </dd> 
<dt>&quot;--geopoints.points.palette.generate.on&quot;</dt> 
<dd>Type : &quot;BOOLEAN&quot; <p>Default : &quot;FALSE&quot;</p> <p>Description : Generate values</p> </dd> 
<dt>&quot;--geopoints.points.palette.linear.on&quot;</dt> 
<dd>Type : &quot;BOOLEAN&quot; <p>Default : &quot;FALSE&quot;</p> <p>Description : Linear colorbar display</p> </dd> 
<dt>&quot;--geopoints.points.palette.max&quot;</dt> 
<dd>Type : &quot;FLOAT&quot; <p>Default : -3.40282e+38</p> <p>Description : Palette max value</p> </dd> 
<dt>&quot;--geopoints.points.palette.min&quot;</dt> 
<dd>Type : &quot;FLOAT&quot; <p>Default : 3.40282e+38</p> <p>Description : Palette min value</p> </dd> 
<dt>&quot;--geopoints.points.palette.name&quot;</dt> 
<dd>Type : &quot;PALETTE-NAME&quot; <p>Default : &quot;none&quot;</p> <p>Description : Palette name</p> </dd> 
<dt>&quot;--geopoints.points.palette.ncolors&quot;</dt> 
<dd>Type : &quot;INTEGER&quot; <p>Default : 256</p> <p>Description : Number of colors</p> </dd> 
<dt>&quot;--geopoints.points.palette.offset&quot;</dt> 
<dd>Type : &quot;FLOAT&quot; <p>Default : 0</p> <p>Description : Offset for colorbar figures</p> </dd> 
<dt>&quot;--geopoints.points.palette.rainbow.direct.on&quot;</dt> 
<dd>Type : &quot;BOOLEAN&quot; <p>Default : &quot;FALSE&quot;</p> <p>Description : Direct/indirect rainbow</p> </dd> 
<dt>&quot;--geopoints.points.palette.rainbow.on&quot;</dt> 
<dd>Type : &quot;BOOLEAN&quot; <p>Default : &quot;FALSE&quot;</p> <p>Description : Generate rainbow palette</p> </dd> 
<dt>&quot;--geopoints.points.palette.scale&quot;</dt> 
<dd>Type : &quot;FLOAT&quot; <p>Default : 1</p> <p>Description : Scale for colorbar figures</p> </dd> 
<dt>&quot;--geopoints.points.palette.values&quot;</dt> 
<dd>Type : &quot;FLOAT-LIST&quot; <p>Default : &quot;&quot;</p> <p>Description : Palette values</p> </dd> 
<dt>&quot;--geopoints.points.scale&quot;</dt> 
<dd>Type : &quot;SCALE&quot; <p>Default : 1</p> <p>Description : Scale</p> </dd> 
<dt>&quot;--geopoints.points.size.value&quot;</dt> 
<dd>Type : &quot;FLOAT&quot; <p>Default : 1</p> <p>Description : Point size</p> </dd> 
<dt>&quot;--geopoints.points.size.variable.on&quot;</dt> 
<dd>Type : &quot;BOOLEAN&quot; <p>Default : &quot;FALSE&quot;</p> <p>Description : Enable variable point size</p> </dd> 
<dt>&quot;--geopoints.points.visible.on&quot;</dt> 
<dd>Type : &quot;BOOLEAN&quot; <p>Default : &quot;TRUE&quot;</p> <p>Description : Points are visible</p> </dd> 
<dt>&quot;--geopoints.time.on&quot;</dt> 
<dd>Type : &quot;BOOLEAN&quot; <p>Default : &quot;FALSE&quot;</p> <p>Description : Make points appear with time</p> </dd> 
<dt>&quot;--geopoints.time.rate&quot;</dt> 
<dd>Type : &quot;INTEGER&quot; <p>Default : 1</p> <p>Description : Number of points to add at each new frame</p> </dd> 
<dt>&quot;--geopoints.val&quot;</dt> 
<dd>Type : &quot;STRING&quot; <p>Default : &quot;&quot;</p> <p>Description : Value field name</p> </dd> 
<dt>&quot;--grid.color&quot;</dt> 
<dd>Type : &quot;COLOR&quot; <p>Default : &quot;#00ff00ff&quot;</p> <p>Description : Grid color</p> </dd> 
<dt>&quot;--grid.dash_length&quot;</dt> 
<dd>Type : &quot;FLOAT&quot; <p>Default : 4</p> <p>Description : Dash length in degrees</p> </dd> 
<dt>&quot;--grid.interval&quot;</dt> 
<dd>Type : &quot;INTEGER&quot; <p>Default : 2</p> <p>Description : Interval between non dashed lines</p> </dd> 
<dt>&quot;--grid.labels.angle&quot;</dt> 
<dd>Type : &quot;FLOAT&quot; <p>Default : 0</p> <p>Description : Angle of labels</p> </dd> 
<dt>&quot;--grid.labels.font.bitmap.path&quot;</dt> 
<dd>Type : &quot;PATH&quot; <p>Default : &quot;fonts/08.bmp&quot;</p> <p>Description : Bitmap path</p> </dd> 
<dt>&quot;--grid.labels.font.bitmap.scale&quot;</dt> 
<dd>Type : &quot;FLOAT&quot; <p>Default : 0.05</p> <p>Description : Bitmap scale</p> </dd> 
<dt>&quot;--grid.labels.font.color.background&quot;</dt> 
<dd>Type : &quot;COLOR&quot; <p>Default : &quot;#00000000&quot;</p> <p>Description : Background color</p> </dd> 
<dt>&quot;--grid.labels.font.color.foreground&quot;</dt> 
<dd>Type : &quot;COLOR&quot; <p>Default : &quot;#ffffffff&quot;</p> <p>Description : Foreground color</p> </dd> 
<dt>&quot;--grid.labels.lat&quot;</dt> 
<dd>Type : &quot;LATITUDE&quot; <p>Default : 0</p> <p>Description : Latitude of longitude labels</p> </dd> 
<dt>&quot;--grid.labels.lon&quot;</dt> 
<dd>Type : &quot;LONGITUDE&quot; <p>Default : 0</p> <p>Description : Longitude of latitude labels</p> </dd> 
<dt>&quot;--grid.labels.on&quot;</dt> 
<dd>Type : &quot;BOOLEAN&quot; <p>Default : &quot;FALSE&quot;</p> <p>Description : Enable labels</p> </dd> 
<dt>&quot;--grid.on&quot;</dt> 
<dd>Type : &quot;BOOLEAN&quot; <p>Default : &quot;FALSE&quot;</p> <p>Description : Display grid</p> </dd> 
<dt>&quot;--grid.points&quot;</dt> 
<dd>Type : &quot;INTEGER&quot; <p>Default : 200</p> <p>Description : Number of points along a parallel</p> </dd> 
<dt>&quot;--grid.resolution&quot;</dt> 
<dd>Type : &quot;INTEGER&quot; <p>Default : 9</p> <p>Description : Grid resolution</p> </dd> 
<dt>&quot;--grid.scale&quot;</dt> 
<dd>Type : &quot;SCALE&quot; <p>Default : 1.005</p> <p>Description : Grid scale</p> </dd> 
<dt>&quot;--grid.visible.on&quot;</dt> 
<dd>Type : &quot;BOOLEAN&quot; <p>Default : &quot;TRUE&quot;</p> <p>Description : Grid is visible</p> </dd> 
<dt>&quot;--land.layers[0].color&quot;</dt> 
<dd>Type : &quot;COLOR&quot; <p>Default : &quot;#ffe2abff&quot;</p> <p>Description : Land color</p> </dd> 
<dt>&quot;--land.layers[0].on&quot;</dt> 
<dd>Type : &quot;BOOLEAN&quot; <p>Default : &quot;TRUE&quot;</p> <p>Description : Enable</p> </dd> 
<dt>&quot;--land.layers[0].path&quot;</dt> 
<dd>Type : &quot;PATH&quot; <p>Default : &quot;coastlines/shp/GSHHS_c_L1.shp&quot;</p> <p>Description : Path to coastlines</p> </dd> 
<dt>&quot;--land.layers[0].scale&quot;</dt> 
<dd>Type : &quot;SCALE&quot; <p>Default : 1</p> <p>Description : Scale</p> </dd> 
<dt>&quot;--land.layers[0].selector&quot;</dt> 
<dd>Type : &quot;STRING&quot; <p>Default : &quot;&quot;</p> <p>Description : Shape selection</p> </dd> 
<dt>&quot;--land.layers[0].subdivision.angle&quot;</dt> 
<dd>Type : &quot;FLOAT&quot; <p>Default : 1</p> <p>Description : Angle max for subdivision</p> </dd> 
<dt>&quot;--land.layers[0].subdivision.on&quot;</dt> 
<dd>Type : &quot;BOOLEAN&quot; <p>Default : &quot;TRUE&quot;</p> <p>Description : Enable subdivision</p> </dd> 
<dt>&quot;--land.on&quot;</dt> 
<dd>Type : &quot;BOOLEAN&quot; <p>Default : &quot;FALSE&quot;</p> <p>Description : Enable land</p> </dd> 
<dt>&quot;--land.visible.on&quot;</dt> 
<dd>Type : &quot;BOOLEAN&quot; <p>Default : &quot;TRUE&quot;</p> <p>Description : Land is visible</p> </dd> 
<dt>&quot;--landscape.color&quot;</dt> 
<dd>Type : &quot;COLOR&quot; <p>Default : &quot;#00000000&quot;</p> <p>Description : Color</p> </dd> 
<dt>&quot;--landscape.flat.on&quot;</dt> 
<dd>Type : &quot;BOOLEAN&quot; <p>Default : &quot;TRUE&quot;</p> <p>Description : Make Earth flat</p> </dd> 
<dt>&quot;--landscape.geometry.check.on&quot;</dt> 
<dd>Type : &quot;BOOLEAN&quot; <p>Default : &quot;FALSE&quot;</p> <p>Description : Check geometry</p> </dd> 
<dt>&quot;--landscape.geometry.frame.color1&quot;</dt> 
<dd>Type : &quot;COLOR&quot; <p>Default : &quot;#ffffffff&quot;</p> <p>Description : First frame color</p> </dd> 
<dt>&quot;--landscape.geometry.frame.color2&quot;</dt> 
<dd>Type : &quot;COLOR&quot; <p>Default : &quot;#505050ff&quot;</p> <p>Description : Second frame color</p> </dd> 
<dt>&quot;--landscape.geometry.frame.dlat&quot;</dt> 
<dd>Type : &quot;FLOAT&quot; <p>Default : 10</p> <p>Description : Latitude interval</p> </dd> 
<dt>&quot;--landscape.geometry.frame.dlon&quot;</dt> 
<dd>Type : &quot;FLOAT&quot; <p>Default : 10</p> <p>Description : Longitude interval</p> </dd> 
<dt>&quot;--landscape.geometry.frame.on&quot;</dt> 
<dd>Type : &quot;BOOLEAN&quot; <p>Default : &quot;FALSE&quot;</p> <p>Description : Draw frame around domain</p> </dd> 
<dt>&quot;--landscape.geometry.frame.width&quot;</dt> 
<dd>Type : &quot;FLOAT&quot; <p>Default : 0</p> <p>Description : Frame width</p> </dd> 
<dt>&quot;--landscape.geometry.gaussian.apply_norm_scale.on&quot;</dt> 
<dd>Type : &quot;BOOLEAN&quot; <p>Default : &quot;TRUE&quot;</p> <p>Description : Apply norm scaling</p> </dd> 
<dt>&quot;--landscape.geometry.gaussian.fit.on&quot;</dt> 
<dd>Type : &quot;BOOLEAN&quot; <p>Default : &quot;FALSE&quot;</p> <p>Description : Fit Gaussian latitude retrieval</p> </dd> 
<dt>&quot;--landscape.geometry.gencoords.on&quot;</dt> 
<dd>Type : &quot;BOOLEAN&quot; <p>Default : &quot;FALSE&quot;</p> <p>Description : Generate coordinates on GPU when possible</p> </dd> 
<dt>&quot;--landscape.geometry.height.on&quot;</dt> 
<dd>Type : &quot;BOOLEAN&quot; <p>Default : &quot;FALSE&quot;</p> <p>Description : Enable height</p> </dd> 
<dt>&quot;--landscape.geometry.height.path&quot;</dt> 
<dd>Type : &quot;FIELD-REF&quot; <p>Default : &quot;&quot;</p> <p>Description : Height field path</p> </dd> 
<dt>&quot;--landscape.geometry.height.scale&quot;</dt> 
<dd>Type : &quot;FLOAT&quot; <p>Default : 0.05</p> <p>Description : Scale to apply to height field</p> </dd> 
<dt>&quot;--landscape.geometry.subgrid.on&quot;</dt> 
<dd>Type : &quot;BOOLEAN&quot; <p>Default : &quot;FALSE&quot;</p> <p>Description : Create subgrid</p> </dd> 
<dt>&quot;--landscape.geometry.triangle_strip.on&quot;</dt> 
<dd>Type : &quot;BOOLEAN&quot; <p>Default : &quot;TRUE&quot;</p> <p>Description : Enable use of triangle strip</p> </dd> 
<dt>&quot;--landscape.grid.number_of_latitudes&quot;</dt> 
<dd>Type : &quot;INTEGER&quot; <p>Default : 500</p> <p>Description : Number of latitudes</p> </dd> 
<dt>&quot;--landscape.grid.path&quot;</dt> 
<dd>Type : &quot;STRING&quot; <p>Default : &quot;&quot;</p> <p>Description : Take geometry from this file</p> </dd> 
<dt>&quot;--landscape.lonlat.position.lat1&quot;</dt> 
<dd>Type : &quot;FLOAT&quot; <p>Default : -90</p> <p>Description : First latitude of display</p> </dd> 
<dt>&quot;--landscape.lonlat.position.lat2&quot;</dt> 
<dd>Type : &quot;FLOAT&quot; <p>Default : 90</p> <p>Description : Last latitude of display</p> </dd> 
<dt>&quot;--landscape.lonlat.position.lon1&quot;</dt> 
<dd>Type : &quot;FLOAT&quot; <p>Default : -180</p> <p>Description : First longitude of display</p> </dd> 
<dt>&quot;--landscape.lonlat.position.lon2&quot;</dt> 
<dd>Type : &quot;FLOAT&quot; <p>Default : 180</p> <p>Description : Last longitude of display</p> </dd> 
<dt>&quot;--landscape.on&quot;</dt> 
<dd>Type : &quot;BOOLEAN&quot; <p>Default : &quot;FALSE&quot;</p> <p>Description : Enable landscape</p> </dd> 
<dt>&quot;--landscape.path&quot;</dt> 
<dd>Type : &quot;STRING&quot; <p>Default : &quot;landscape/Whole_world_-_land_and_oceans_08000.png&quot;</p> <p>Description : Path to landscape image in BMP format</p> </dd> 
<dt>&quot;--landscape.projection&quot;</dt> 
<dd>Type : &quot;STRING&quot; <p>Default : &quot;LONLAT&quot;</p> <p>Description : Projection : LONLAT or WEBMERCATOR</p> </dd> 
<dt>&quot;--landscape.scale&quot;</dt> 
<dd>Type : &quot;SCALE&quot; <p>Default : 1</p> <p>Description : Scale</p> </dd> 
<dt>&quot;--landscape.visible.on&quot;</dt> 
<dd>Type : &quot;BOOLEAN&quot; <p>Default : &quot;TRUE&quot;</p> <p>Description : Landscape is visible</p> </dd> 
<dt>&quot;--landscape.wireframe.on&quot;</dt> 
<dd>Type : &quot;BOOLEAN&quot; <p>Default : &quot;FALSE&quot;</p> <p>Description : Draw landscape in wireframe mode</p> </dd> 
<dt>&quot;--mapscale.color1&quot;</dt> 
<dd>Type : &quot;COLOR&quot; <p>Default : &quot;#ffffffff&quot;</p> <p>Description : First color</p> </dd> 
<dt>&quot;--mapscale.color2&quot;</dt> 
<dd>Type : &quot;COLOR&quot; <p>Default : &quot;#505050ff&quot;</p> <p>Description : Second color</p> </dd> 
<dt>&quot;--mapscale.font.bitmap.path&quot;</dt> 
<dd>Type : &quot;PATH&quot; <p>Default : &quot;fonts/16.bmp&quot;</p> <p>Description : Bitmap path</p> </dd> 
<dt>&quot;--mapscale.font.bitmap.scale&quot;</dt> 
<dd>Type : &quot;FLOAT&quot; <p>Default : 0.02</p> <p>Description : Bitmap scale</p> </dd> 
<dt>&quot;--mapscale.font.color.background&quot;</dt> 
<dd>Type : &quot;COLOR&quot; <p>Default : &quot;#00000000&quot;</p> <p>Description : Background color</p> </dd> 
<dt>&quot;--mapscale.font.color.foreground&quot;</dt> 
<dd>Type : &quot;COLOR&quot; <p>Default : &quot;#ffffffff&quot;</p> <p>Description : Foreground color</p> </dd> 
<dt>&quot;--mapscale.on&quot;</dt> 
<dd>Type : &quot;BOOLEAN&quot; <p>Default : &quot;FALSE&quot;</p> <p>Description : Activate mapscale</p> </dd> 
<dt>&quot;--mapscale.position.xmax&quot;</dt> 
<dd>Type : &quot;FLOAT&quot; <p>Default : 0.25</p> <p>Description : Mapscale xmax</p> </dd> 
<dt>&quot;--mapscale.position.xmin&quot;</dt> 
<dd>Type : &quot;FLOAT&quot; <p>Default : 0.05</p> <p>Description : Mapscale xmin</p> </dd> 
<dt>&quot;--mapscale.position.ymax&quot;</dt> 
<dd>Type : &quot;FLOAT&quot; <p>Default : 0.07</p> <p>Description : Mapscale ymax</p> </dd> 
<dt>&quot;--mapscale.position.ymin&quot;</dt> 
<dd>Type : &quot;FLOAT&quot; <p>Default : 0.05</p> <p>Description : Mapscale ymin</p> </dd> 
<dt>&quot;--render.antialiasing.on&quot;</dt> 
<dd>Type : &quot;BOOLEAN&quot; <p>Default : &quot;TRUE&quot;</p> <p>Description : Enable antialiasing</p> </dd> 
<dt>&quot;--render.antialiasing.samples&quot;</dt> 
<dd>Type : &quot;INTEGER&quot; <p>Default : 4</p> <p>Description : Samples for antialiasing</p> </dd> 
<dt>&quot;--render.debug.on&quot;</dt> 
<dd>Type : &quot;BOOLEAN&quot; <p>Default : &quot;FALSE&quot;</p> <p>Description : Enable OpenGL debugging</p> </dd> 
<dt>&quot;--render.fullscreen.on&quot;</dt> 
<dd>Type : &quot;BOOLEAN&quot; <p>Default : &quot;FALSE&quot;</p> <p>Description : Window in fullscreen mode</p> </dd> 
<dt>&quot;--render.fullscreen.x.on&quot;</dt> 
<dd>Type : &quot;BOOLEAN&quot; <p>Default : &quot;FALSE&quot;</p> <p>Description : Window in fullscreen mode in X direction</p> </dd> 
<dt>&quot;--render.fullscreen.y.on&quot;</dt> 
<dd>Type : &quot;BOOLEAN&quot; <p>Default : &quot;FALSE&quot;</p> <p>Description : Window in fullscreen mode in Y direction</p> </dd> 
<dt>&quot;--render.height&quot;</dt> 
<dd>Type : &quot;INTEGER&quot; <p>Default : 800</p> <p>Description : Window height</p> </dd> 
<dt>&quot;--render.info.on&quot;</dt> 
<dd>Type : &quot;BOOLEAN&quot; <p>Default : &quot;FALSE&quot;</p> <p>Description : Show hardware info</p> </dd> 
<dt>&quot;--render.offscreen.format&quot;</dt> 
<dd>Type : &quot;STRING&quot; <p>Default : &quot;snapshot_%N.png&quot;</p> <p>Description : PNG format output</p> </dd> 
<dt>&quot;--render.offscreen.frames&quot;</dt> 
<dd>Type : &quot;INTEGER&quot; <p>Default : 1</p> <p>Description : Number of frames to issue in offline mode</p> </dd> 
<dt>&quot;--render.offscreen.on&quot;</dt> 
<dd>Type : &quot;BOOLEAN&quot; <p>Default : &quot;FALSE&quot;</p> <p>Description : Run in offline mode</p> </dd> 
<dt>&quot;--render.opengl.version&quot;</dt> 
<dd>Type : &quot;FLOAT&quot; <p>Default : 4.3</p> <p>Description : OpenGL version</p> </dd> 
<dt>&quot;--render.position.x&quot;</dt> 
<dd>Type : &quot;INTEGER&quot; <p>Default : -1</p> <p>Description : Window x position</p> </dd> 
<dt>&quot;--render.position.y&quot;</dt> 
<dd>Type : &quot;INTEGER&quot; <p>Default : -1</p> <p>Description : Window y position</p> </dd> 
<dt>&quot;--render.statistics.on&quot;</dt> 
<dd>Type : &quot;BOOLEAN&quot; <p>Default : &quot;FALSE&quot;</p> <p>Description : Issue statistics when window is closed</p> </dd> 
<dt>&quot;--render.title&quot;</dt> 
<dd>Type : &quot;STRING&quot; <p>Default : &quot;&quot;</p> <p>Description : Window title</p> </dd> 
<dt>&quot;--render.width&quot;</dt> 
<dd>Type : &quot;INTEGER&quot; <p>Default : 800</p> <p>Description : Window width</p> </dd> 
<dt>&quot;--review.on&quot;</dt> 
<dd>Type : &quot;BOOLEAN&quot; <p>Default : &quot;FALSE&quot;</p> <p>Description : Enable review mode</p> </dd> 
<dt>&quot;--review.path&quot;</dt> 
<dd>Type : &quot;PATH&quot; <p>Default : &quot;&quot;</p> <p>Description : File to review</p> </dd> 
<dt>&quot;--rivers.lines.color&quot;</dt> 
<dd>Type : &quot;COLOR&quot; <p>Default : &quot;#ffffffff&quot;</p> <p>Description : Coastlines color</p> </dd> 
<dt>&quot;--rivers.lines.format&quot;</dt> 
<dd>Type : &quot;STRING&quot; <p>Default : &quot;gshhg&quot;</p> <p>Description : Input format</p> </dd> 
<dt>&quot;--rivers.lines.latmax&quot;</dt> 
<dd>Type : &quot;FLOAT&quot; <p>Default : 0</p> <p>Description : Maximum latitude</p> </dd> 
<dt>&quot;--rivers.lines.latmin&quot;</dt> 
<dd>Type : &quot;FLOAT&quot; <p>Default : 0</p> <p>Description : Minimum latitude</p> </dd> 
<dt>&quot;--rivers.lines.lonmax&quot;</dt> 
<dd>Type : &quot;FLOAT&quot; <p>Default : 0</p> <p>Description : Maximum longitude</p> </dd> 
<dt>&quot;--rivers.lines.lonmin&quot;</dt> 
<dd>Type : &quot;FLOAT&quot; <p>Default : 0</p> <p>Description : Minimum longitude</p> </dd> 
<dt>&quot;--rivers.lines.path&quot;</dt> 
<dd>Type : &quot;STRING&quot; <p>Default : &quot;coastlines/gshhg/WDBII_bin/wdb_rivers_f.b&quot;</p> <p>Description : Path to lines file</p> </dd> 
<dt>&quot;--rivers.lines.scale&quot;</dt> 
<dd>Type : &quot;SCALE&quot; <p>Default : 1.005</p> <p>Description : Coastlines scale</p> </dd> 
<dt>&quot;--rivers.lines.selector&quot;</dt> 
<dd>Type : &quot;STRING&quot; <p>Default : &quot;&quot;</p> <p>Description : Selector</p> </dd> 
<dt>&quot;--rivers.lines.visible.on&quot;</dt> 
<dd>Type : &quot;BOOLEAN&quot; <p>Default : &quot;TRUE&quot;</p> <p>Description : Lines are visible</p> </dd> 
<dt>&quot;--rivers.on&quot;</dt> 
<dd>Type : &quot;BOOLEAN&quot; <p>Default : &quot;FALSE&quot;</p> <p>Description : Display rivers</p> </dd> 
<dt>&quot;--scene.center.gridpoint&quot;</dt> 
<dd>Type : &quot;INTEGER&quot; <p>Default : -1</p> <p>Description : Rank of grid point to set focus on</p> </dd> 
<dt>&quot;--scene.center.on&quot;</dt> 
<dd>Type : &quot;BOOLEAN&quot; <p>Default : &quot;FALSE&quot;</p> <p>Description : Center on first field</p> </dd> 
<dt>&quot;--scene.date.font.bitmap.path&quot;</dt> 
<dd>Type : &quot;PATH&quot; <p>Default : &quot;fonts/08.bmp&quot;</p> <p>Description : Bitmap path</p> </dd> 
<dt>&quot;--scene.date.font.bitmap.scale&quot;</dt> 
<dd>Type : &quot;FLOAT&quot; <p>Default : 0.05</p> <p>Description : Bitmap scale</p> </dd> 
<dt>&quot;--scene.date.font.color.background&quot;</dt> 
<dd>Type : &quot;COLOR&quot; <p>Default : &quot;#00000000&quot;</p> <p>Description : Background color</p> </dd> 
<dt>&quot;--scene.date.font.color.foreground&quot;</dt> 
<dd>Type : &quot;COLOR&quot; <p>Default : &quot;#ffffffff&quot;</p> <p>Description : Foreground color</p> </dd> 
<dt>&quot;--scene.date.on&quot;</dt> 
<dd>Type : &quot;BOOLEAN&quot; <p>Default : &quot;FALSE&quot;</p> <p>Description : Display date</p> </dd> 
<dt>&quot;--scene.image.align&quot;</dt> 
<dd>Type : &quot;STRING&quot; <p>Default : &quot;&quot;</p> <p>Description : Image alignment</p> </dd> 
<dt>&quot;--scene.image.on&quot;</dt> 
<dd>Type : &quot;BOOLEAN&quot; <p>Default : &quot;FALSE&quot;</p> <p>Description : Enable image display</p> </dd> 
<dt>&quot;--scene.image.path&quot;</dt> 
<dd>Type : &quot;PATH&quot; <p>Default : &quot;&quot;</p> <p>Description : Path to image</p> </dd> 
<dt>&quot;--scene.image.x0&quot;</dt> 
<dd>Type : &quot;FLOAT&quot; <p>Default : 0</p> <p>Description : Left abscissa</p> </dd> 
<dt>&quot;--scene.image.x1&quot;</dt> 
<dd>Type : &quot;FLOAT&quot; <p>Default : 1</p> <p>Description : Right abscissa</p> </dd> 
<dt>&quot;--scene.image.y0&quot;</dt> 
<dd>Type : &quot;FLOAT&quot; <p>Default : 0</p> <p>Description : Lower ordinate</p> </dd> 
<dt>&quot;--scene.image.y1&quot;</dt> 
<dd>Type : &quot;FLOAT&quot; <p>Default : 1</p> <p>Description : Upper ordinate</p> </dd> 
<dt>&quot;--scene.interpolation.frames&quot;</dt> 
<dd>Type : &quot;INTEGER&quot; <p>Default : 10</p> <p>Description : Number of frames</p> </dd> 
<dt>&quot;--scene.interpolation.on&quot;</dt> 
<dd>Type : &quot;BOOLEAN&quot; <p>Default : &quot;FALSE&quot;</p> <p>Description : Enable interpolation</p> </dd> 
<dt>&quot;--scene.light.date&quot;</dt> 
<dd>Type : &quot;DATE&quot; <p>Default : &quot;0000/00/00_00:00:00&quot;</p> <p>Description : Date for sunlight position</p> </dd> 
<dt>&quot;--scene.light.date_from_grib.on&quot;</dt> 
<dd>Type : &quot;BOOLEAN&quot; <p>Default : &quot;FALSE&quot;</p> <p>Description : Calculate light position from GRIB date</p> </dd> 
<dt>&quot;--scene.light.lat&quot;</dt> 
<dd>Type : &quot;LATITUDE&quot; <p>Default : 0</p> <p>Description : Light latitude</p> </dd> 
<dt>&quot;--scene.light.lon&quot;</dt> 
<dd>Type : &quot;LONGITUDE&quot; <p>Default : 0</p> <p>Description : Light longitude</p> </dd> 
<dt>&quot;--scene.light.night&quot;</dt> 
<dd>Type : &quot;FLOAT&quot; <p>Default : 0.1</p> <p>Description : Fraction of light during for night</p> </dd> 
<dt>&quot;--scene.light.on&quot;</dt> 
<dd>Type : &quot;BOOLEAN&quot; <p>Default : &quot;FALSE&quot;</p> <p>Description : Enable light</p> </dd> 
<dt>&quot;--scene.light.rotate.on&quot;</dt> 
<dd>Type : &quot;BOOLEAN&quot; <p>Default : &quot;FALSE&quot;</p> <p>Description : Make sunlight move</p> </dd> 
<dt>&quot;--scene.light.rotate.rate&quot;</dt> 
<dd>Type : &quot;FLOAT&quot; <p>Default : 1</p> <p>Description : Rate of rotation : angle/frame</p> </dd> 
<dt>&quot;--scene.lon_at_hour&quot;</dt> 
<dd>Type : &quot;FLOAT&quot; <p>Default : -1</p> <p>Description : Set longitude at solar time</p> </dd> 
<dt>&quot;--scene.rotate_earth.on&quot;</dt> 
<dd>Type : &quot;BOOLEAN&quot; <p>Default : &quot;FALSE&quot;</p> <p>Description : Make earth rotate</p> </dd> 
<dt>&quot;--scene.rotate_earth.rate&quot;</dt> 
<dd>Type : &quot;FLOAT&quot; <p>Default : 1</p> <p>Description : Rate of rotation : angle/frame</p> </dd> 
<dt>&quot;--scene.select.field_rank&quot;</dt> 
<dd>Type : &quot;INTEGER&quot; <p>Default : 0</p> <p>Description : Rank of field to select</p> </dd> 
<dt>&quot;--scene.text.a&quot;</dt> 
<dd>Type : &quot;STRING-LIST&quot; <p>Default : &quot;&quot;</p> <p>Description : Text alignment</p> </dd> 
<dt>&quot;--scene.text.font.bitmap.path&quot;</dt> 
<dd>Type : &quot;PATH&quot; <p>Default : &quot;fonts/08.bmp&quot;</p> <p>Description : Bitmap path</p> </dd> 
<dt>&quot;--scene.text.font.bitmap.scale&quot;</dt> 
<dd>Type : &quot;FLOAT&quot; <p>Default : 0.05</p> <p>Description : Bitmap scale</p> </dd> 
<dt>&quot;--scene.text.font.color.background&quot;</dt> 
<dd>Type : &quot;COLOR&quot; <p>Default : &quot;#00000000&quot;</p> <p>Description : Background color</p> </dd> 
<dt>&quot;--scene.text.font.color.foreground&quot;</dt> 
<dd>Type : &quot;COLOR&quot; <p>Default : &quot;#ffffffff&quot;</p> <p>Description : Foreground color</p> </dd> 
<dt>&quot;--scene.text.on&quot;</dt> 
<dd>Type : &quot;BOOLEAN&quot; <p>Default : &quot;FALSE&quot;</p> <p>Description : Enable text</p> </dd> 
<dt>&quot;--scene.text.s&quot;</dt> 
<dd>Type : &quot;STRING-LIST&quot; <p>Default : &quot;&quot;</p> <p>Description : Strings to be displayed</p> </dd> 
<dt>&quot;--scene.text.x&quot;</dt> 
<dd>Type : &quot;FLOAT-LIST&quot; <p>Default : &quot;&quot;</p> <p>Description : Coordinates of strings</p> </dd> 
<dt>&quot;--scene.text.y&quot;</dt> 
<dd>Type : &quot;FLOAT-LIST&quot; <p>Default : &quot;&quot;</p> <p>Description : Coordinates of strings</p> </dd> 
<dt>&quot;--scene.title.a&quot;</dt> 
<dd>Type : &quot;STRING&quot; <p>Default : &quot;NW&quot;</p> <p>Description : Alignment</p> </dd> 
<dt>&quot;--scene.title.font.bitmap.path&quot;</dt> 
<dd>Type : &quot;PATH&quot; <p>Default : &quot;fonts/08.bmp&quot;</p> <p>Description : Bitmap path</p> </dd> 
<dt>&quot;--scene.title.font.bitmap.scale&quot;</dt> 
<dd>Type : &quot;FLOAT&quot; <p>Default : 0.05</p> <p>Description : Bitmap scale</p> </dd> 
<dt>&quot;--scene.title.font.color.background&quot;</dt> 
<dd>Type : &quot;COLOR&quot; <p>Default : &quot;#00000000&quot;</p> <p>Description : Background color</p> </dd> 
<dt>&quot;--scene.title.font.color.foreground&quot;</dt> 
<dd>Type : &quot;COLOR&quot; <p>Default : &quot;#ffffffff&quot;</p> <p>Description : Foreground color</p> </dd> 
<dt>&quot;--scene.title.on&quot;</dt> 
<dd>Type : &quot;BOOLEAN&quot; <p>Default : &quot;FALSE&quot;</p> <p>Description : Enable title</p> </dd> 
<dt>&quot;--scene.title.text&quot;</dt> 
<dd>Type : &quot;STRING&quot; <p>Default : &quot;&quot;</p> <p>Description : Title</p> </dd> 
<dt>&quot;--scene.title.x&quot;</dt> 
<dd>Type : &quot;FLOAT&quot; <p>Default : 0</p> <p>Description : Coordinates</p> </dd> 
<dt>&quot;--scene.title.y&quot;</dt> 
<dd>Type : &quot;FLOAT&quot; <p>Default : 1</p> <p>Description : Coordinates</p> </dd> 
<dt>&quot;--scene.travelling.frames&quot;</dt> 
<dd>Type : &quot;INTEGER&quot; <p>Default : 100</p> <p>Description : Number of frames</p> </dd> 
<dt>&quot;--scene.travelling.on&quot;</dt> 
<dd>Type : &quot;BOOLEAN&quot; <p>Default : &quot;FALSE&quot;</p> <p>Description : Enable travelling</p> </dd> 
<dt>&quot;--scene.travelling.pos1.fov&quot;</dt> 
<dd>Type : &quot;FLOAT&quot; <p>Default : 0</p> <p>Description : Field of view</p> </dd> 
<dt>&quot;--scene.travelling.pos1.lat&quot;</dt> 
<dd>Type : &quot;LATITUDE&quot; <p>Default : 0</p> <p>Description : Latitude</p> </dd> 
<dt>&quot;--scene.travelling.pos1.lon&quot;</dt> 
<dd>Type : &quot;LONGITUDE&quot; <p>Default : 0</p> <p>Description : Longitude</p> </dd> 
<dt>&quot;--scene.travelling.pos2.fov&quot;</dt> 
<dd>Type : &quot;FLOAT&quot; <p>Default : 0</p> <p>Description : Field of view</p> </dd> 
<dt>&quot;--scene.travelling.pos2.lat&quot;</dt> 
<dd>Type : &quot;LATITUDE&quot; <p>Default : 0</p> <p>Description : Latitude</p> </dd> 
<dt>&quot;--scene.travelling.pos2.lon&quot;</dt> 
<dd>Type : &quot;LONGITUDE&quot; <p>Default : 0</p> <p>Description : Longitude</p> </dd> 
<dt>&quot;--shell.on&quot;</dt> 
<dd>Type : &quot;BOOLEAN&quot; <p>Default : &quot;FALSE&quot;</p> <p>Description : Run command line</p> </dd> 
<dt>&quot;--shell.prompt.on&quot;</dt> 
<dd>Type : &quot;BOOLEAN&quot; <p>Default : &quot;FALSE&quot;</p> <p>Description : Start interactive session after batch script completion</p> </dd> 
<dt>&quot;--ticks.E.dlat&quot;</dt> 
<dd>Type : &quot;FLOAT&quot; <p>Default : 10</p> <p>Description : Latitude interval</p> </dd> 
<dt>&quot;--ticks.E.dlon&quot;</dt> 
<dd>Type : &quot;FLOAT&quot; <p>Default : 10</p> <p>Description : Longitude interval</p> </dd> 
<dt>&quot;--ticks.E.nswe.on&quot;</dt> 
<dd>Type : &quot;BOOLEAN&quot; <p>Default : &quot;FALSE&quot;</p> <p>Description : North/South/West/East labels instead of +/-</p> </dd> 
<dt>&quot;--ticks.E.on&quot;</dt> 
<dd>Type : &quot;BOOLEAN&quot; <p>Default : &quot;TRUE&quot;</p> <p>Description : Enable side</p> </dd> 
<dt>&quot;--ticks.N.dlat&quot;</dt> 
<dd>Type : &quot;FLOAT&quot; <p>Default : 10</p> <p>Description : Latitude interval</p> </dd> 
<dt>&quot;--ticks.N.dlon&quot;</dt> 
<dd>Type : &quot;FLOAT&quot; <p>Default : 10</p> <p>Description : Longitude interval</p> </dd> 
<dt>&quot;--ticks.N.nswe.on&quot;</dt> 
<dd>Type : &quot;BOOLEAN&quot; <p>Default : &quot;FALSE&quot;</p> <p>Description : North/South/West/East labels instead of +/-</p> </dd> 
<dt>&quot;--ticks.N.on&quot;</dt> 
<dd>Type : &quot;BOOLEAN&quot; <p>Default : &quot;TRUE&quot;</p> <p>Description : Enable side</p> </dd> 
<dt>&quot;--ticks.S.dlat&quot;</dt> 
<dd>Type : &quot;FLOAT&quot; <p>Default : 10</p> <p>Description : Latitude interval</p> </dd> 
<dt>&quot;--ticks.S.dlon&quot;</dt> 
<dd>Type : &quot;FLOAT&quot; <p>Default : 10</p> <p>Description : Longitude interval</p> </dd> 
<dt>&quot;--ticks.S.nswe.on&quot;</dt> 
<dd>Type : &quot;BOOLEAN&quot; <p>Default : &quot;FALSE&quot;</p> <p>Description : North/South/West/East labels instead of +/-</p> </dd> 
<dt>&quot;--ticks.S.on&quot;</dt> 
<dd>Type : &quot;BOOLEAN&quot; <p>Default : &quot;TRUE&quot;</p> <p>Description : Enable side</p> </dd> 
<dt>&quot;--ticks.W.dlat&quot;</dt> 
<dd>Type : &quot;FLOAT&quot; <p>Default : 10</p> <p>Description : Latitude interval</p> </dd> 
<dt>&quot;--ticks.W.dlon&quot;</dt> 
<dd>Type : &quot;FLOAT&quot; <p>Default : 10</p> <p>Description : Longitude interval</p> </dd> 
<dt>&quot;--ticks.W.nswe.on&quot;</dt> 
<dd>Type : &quot;BOOLEAN&quot; <p>Default : &quot;FALSE&quot;</p> <p>Description : North/South/West/East labels instead of +/-</p> </dd> 
<dt>&quot;--ticks.W.on&quot;</dt> 
<dd>Type : &quot;BOOLEAN&quot; <p>Default : &quot;TRUE&quot;</p> <p>Description : Enable side</p> </dd> 
<dt>&quot;--ticks.frame.color&quot;</dt> 
<dd>Type : &quot;COLOR&quot; <p>Default : &quot;#ff0000ff&quot;</p> <p>Description : Frame color</p> </dd> 
<dt>&quot;--ticks.frame.on&quot;</dt> 
<dd>Type : &quot;BOOLEAN&quot; <p>Default : &quot;FALSE&quot;</p> <p>Description : Enable frame</p> </dd> 
<dt>&quot;--ticks.frame.width&quot;</dt> 
<dd>Type : &quot;FLOAT&quot; <p>Default : 0.01</p> <p>Description : Frame width</p> </dd> 
<dt>&quot;--ticks.labels.font.bitmap.path&quot;</dt> 
<dd>Type : &quot;PATH&quot; <p>Default : &quot;fonts/08.bmp&quot;</p> <p>Description : Bitmap path</p> </dd> 
<dt>&quot;--ticks.labels.font.bitmap.scale&quot;</dt> 
<dd>Type : &quot;FLOAT&quot; <p>Default : 0.02</p> <p>Description : Bitmap scale</p> </dd> 
<dt>&quot;--ticks.labels.font.color.background&quot;</dt> 
<dd>Type : &quot;COLOR&quot; <p>Default : &quot;#00000000&quot;</p> <p>Description : Background color</p> </dd> 
<dt>&quot;--ticks.labels.font.color.foreground&quot;</dt> 
<dd>Type : &quot;COLOR&quot; <p>Default : &quot;#ffffffff&quot;</p> <p>Description : Foreground color</p> </dd> 
<dt>&quot;--ticks.labels.format&quot;</dt> 
<dd>Type : &quot;STRING&quot; <p>Default : &quot;%+06.2f&quot;</p> <p>Description : Format for tick labels</p> </dd> 
<dt>&quot;--ticks.labels.on&quot;</dt> 
<dd>Type : &quot;BOOLEAN&quot; <p>Default : &quot;FALSE&quot;</p> <p>Description : Display tick labels</p> </dd> 
<dt>&quot;--ticks.lines.color&quot;</dt> 
<dd>Type : &quot;COLOR&quot; <p>Default : &quot;#ffffffff&quot;</p> <p>Description : Tick color</p> </dd> 
<dt>&quot;--ticks.lines.kind&quot;</dt> 
<dd>Type : &quot;INTEGER&quot; <p>Default : 0</p> <p>Description : Tick kind</p> </dd> 
<dt>&quot;--ticks.lines.length&quot;</dt> 
<dd>Type : &quot;FLOAT&quot; <p>Default : 0.025</p> <p>Description : Tick length</p> </dd> 
<dt>&quot;--ticks.lines.on&quot;</dt> 
<dd>Type : &quot;BOOLEAN&quot; <p>Default : &quot;FALSE&quot;</p> <p>Description : Display ticks</p> </dd> 
<dt>&quot;--ticks.lines.width&quot;</dt> 
<dd>Type : &quot;FLOAT&quot; <p>Default : 0.01</p> <p>Description : Tick width</p> </dd> 
<dt>&quot;--ticks.visible.on&quot;</dt> 
<dd>Type : &quot;BOOLEAN&quot; <p>Default : &quot;TRUE&quot;</p> <p>Description : Ticks are visible</p> </dd> 
<dt>&quot;--view.center.on&quot;</dt> 
<dd>Type : &quot;BOOLEAN&quot; <p>Default : &quot;TRUE&quot;</p> <p>Description : Center view</p> </dd> 
<dt>&quot;--view.clip.dlat&quot;</dt> 
<dd>Type : &quot;FLOAT&quot; <p>Default : 5</p> <p>Description : Amount of latitude to clip</p> </dd> 
<dt>&quot;--view.clip.dlon&quot;</dt> 
<dd>Type : &quot;FLOAT&quot; <p>Default : 10</p> <p>Description : Amount of longitude to clip</p> </dd> 
<dt>&quot;--view.clip.on&quot;</dt> 
<dd>Type : &quot;BOOLEAN&quot; <p>Default : &quot;TRUE&quot;</p> <p>Description : Enable Mercator and lat/lon clipping</p> </dd> 
<dt>&quot;--view.clip.xmax&quot;</dt> 
<dd>Type : &quot;FLOAT&quot; <p>Default : 1</p> <p>Description : Max viewport x coordinate</p> </dd> 
<dt>&quot;--view.clip.xmin&quot;</dt> 
<dd>Type : &quot;FLOAT&quot; <p>Default : 0</p> <p>Description : Min viewport x coordinate</p> </dd> 
<dt>&quot;--view.clip.ymax&quot;</dt> 
<dd>Type : &quot;FLOAT&quot; <p>Default : 1</p> <p>Description : Max viewport y coordinate</p> </dd> 
<dt>&quot;--view.clip.ymin&quot;</dt> 
<dd>Type : &quot;FLOAT&quot; <p>Default : 0</p> <p>Description : Min viewport y coordinate</p> </dd> 
<dt>&quot;--view.distance&quot;</dt> 
<dd>Type : &quot;FLOAT&quot; <p>Default : 6</p> <p>Description : Camera distance</p> </dd> 
<dt>&quot;--view.fov&quot;</dt> 
<dd>Type : &quot;ANGLE&quot; <p>Default : 20</p> <p>Description : Camera field of view</p> </dd> 
<dt>&quot;--view.lat&quot;</dt> 
<dd>Type : &quot;LATITUDE&quot; <p>Default : 0</p> <p>Description : Camera latitude</p> </dd> 
<dt>&quot;--view.lon&quot;</dt> 
<dd>Type : &quot;LONGITUDE&quot; <p>Default : 0</p> <p>Description : Camera longitude</p> </dd> 
<dt>&quot;--view.pitch&quot;</dt> 
<dd>Type : &quot;ANGLE&quot; <p>Default : 0</p> <p>Description : Camera pitch</p> </dd> 
<dt>&quot;--view.projection&quot;</dt> 
<dd>Type : &quot;PROJECTION&quot; <p>Default : &quot;XYZ&quot;</p> <p>Description : Mercator XYZ latlon polar_north polar_south</p> </dd> 
<dt>&quot;--view.roll&quot;</dt> 
<dd>Type : &quot;ANGLE&quot; <p>Default : 0</p> <p>Description : Camera roll</p> </dd> 
<dt>&quot;--view.trans.matrix&quot;</dt> 
<dd>Type : &quot;FLOAT-LIST&quot; <p>Default : &quot;&quot;</p> <p>Description : Transformation matrix values</p> </dd> 
<dt>&quot;--view.trans.on&quot;</dt> 
<dd>Type : &quot;BOOLEAN&quot; <p>Default : &quot;FALSE&quot;</p> <p>Description : Enable transformation matrix</p> </dd> 
<dt>&quot;--view.transformation&quot;</dt> 
<dd>Type : &quot;TRANSFORMATION&quot; <p>Default : &quot;PERSPECTIVE&quot;</p> <p>Description : Perspective or orthographic</p> </dd> 
<dt>&quot;--view.yaw&quot;</dt> 
<dd>Type : &quot;ANGLE&quot; <p>Default : 0</p> <p>Description : Camera yaw</p> </dd> 
<dt>&quot;--view.zoom.lat&quot;</dt> 
<dd>Type : &quot;LATITUDE&quot; <p>Default : 46.7</p> <p>Description : Latitude of zoom</p> </dd> 
<dt>&quot;--view.zoom.lon&quot;</dt> 
<dd>Type : &quot;LONGITUDE&quot; <p>Default : 2</p> <p>Description : Longitude of zoom</p> </dd> 
<dt>&quot;--view.zoom.on&quot;</dt> 
<dd>Type : &quot;BOOLEAN&quot; <p>Default : &quot;FALSE&quot;</p> <p>Description : Enable zoom with Schmidt transform</p> </dd> 
<dt>&quot;--view.zoom.stretch&quot;</dt> 
<dd>Type : &quot;FLOAT&quot; <p>Default : 0.5</p> <p>Description : Stretching factor</p> </dd>
</dl> <h2>SEE ALSO</h2>
<p>glgrib page on github.com :</p>
<p>https://github.com/pmarguinaud/glgrib</p>
<p>OpenGL :</p>

<pre>  https://www.opengl.org/
</pre>
<p>GRIB edition 2 :</p>

<pre>  https://community.wmo.int/activity-areas/wis/latest-version
</pre> <h2>AUTHORS</h2>
<p>Philippe Marguinaud (pmarguinaud@hotmail.com)</p>
