---
title: "r3.support(1)"
name: "r3-support"
section: "1"
letter: "r"
url: "/docs/linux/man/1-r3-support/"
description: "r3.support – Allows creation and/or modification of 3D raster map layer support files."
---

<p><i></i><b>r3.support</b> - Allows creation and/or modification of 3D raster map layer support files.</p> <h2>KEYWORDS</h2>
<p>raster3d, metadata, voxel</p> <h2>SYNOPSIS</h2>
<p>r3.support r3.support --help r3.support [-s] map=name [title=phrase] [history=phrase] [unit=string] [vunit=string] [source1=phrase] [source2=phrase] [description=phrase] [raster=string] [loadhistory=name] [savehistory=name] [--overwrite] [--help] [--verbose] [--quiet] [--ui]</p><h3>Flags:</h3><dl> 
<dt><b>-s</b></dt> 
<dd>Update range</dd> 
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
<dt><b>map</b>=<i>name</i> <b>[required]</b></dt> 
<dd>Name of 3D raster map</dd> 
<dt><b>title</b>=<i>phrase</i></dt> 
<dd>Text to use for map title</dd> 
<dt><b>history</b>=<i>phrase</i></dt> 
<dd>Text to append to the next line of the map’s metadata file</dd> 
<dt><b>unit</b>=<i>string</i></dt> 
<dd>The map data unit</dd> 
<dt><b>vunit</b>=<i>string</i></dt> 
<dd>The vertical unit of the map</dd> 
<dt><b>source1</b>=<i>phrase</i></dt> 
<dd>Text to use for data source, line 1</dd> 
<dt><b>source2</b>=<i>phrase</i></dt> 
<dd>Text to use for data source, line 2</dd> 
<dt><b>description</b>=<i>phrase</i></dt> 
<dd>Text to use for data description or keyword(s)</dd> 
<dt><b>raster</b>=<i>string</i></dt> 
<dd>Raster map from which to copy category table</dd> 
<dt><b>loadhistory</b>=<i>name</i></dt> 
<dd>Text file from which to load history</dd> 
<dt><b>savehistory</b>=<i>name</i></dt> 
<dd>Text file in which to save history</dd>
</dl><h2>DESCRIPTION</h2>
<p><b>r3.support</b> allows the user to create and/or edit raster3d map support information. Editing of raster3d map units, history, description and title is supported.</p> <h2>NOTES</h2>
<p>Freeform metadata information is stored in a &quot;hist&quot; file which may be appended to by using the <b>history</b> option. Currently this is limited to text with a maximum line length of 78 characters. Any input larger than this will be wrapped to the next line. All other metadata strings available as standard options are limited to 79 characters.</p> <h2>SEE ALSO</h2>
<p><i></i> <i>r.info,</i> <i>r.timestamp</i> <i></i></p> <h2>AUTHORS</h2>
<p>Soeren Gebbert, vTI/AK, soerengebbert gmooglemail.com <br/> Based on r.support written by Micharl Shapiro, CERL and others</p> <h2>SOURCE CODE</h2>
<p>Available at: r3.support source code (history)</p>
<p>Latest change: Friday Feb 07 19:16:09 2025 in commit: a82a39f673b97fafcfce1604dc3e6015cb96487a</p>
<p>Main index | 3D raster index | Topics index | Keywords index | Graphical index | Full index</p>
<p>© 2003-2026 GRASS Development Team, GRASS 8.5.0 Reference Manual</p>
