---
title: "t.copy(1)"
name: "t-copy"
section: "1"
letter: "t"
url: "/docs/linux/man/1-t-copy/"
description: "t.copy – Creates a copy of a space time raster dataset."
---

<p><i></i><b>t.copy</b> - Creates a copy of a space time raster dataset.</p> <h2>KEYWORDS</h2>
<p>temporal, copy, time</p> <h2>SYNOPSIS</h2>
<p>t.copy t.copy --help t.copy [-c] input=name [type=name] output=name [--overwrite] [--help] [--verbose] [--quiet] [--ui]</p><h3>Flags:</h3><dl> 
<dt><b>-c</b></dt> 
<dd>Also copy maps of the space-time dataset <br/> By default the old maps are only registered in the new dataset.</dd> 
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
<dd>Name of the input space time dataset</dd> 
<dt><b>type</b>=<i>name</i></dt> 
<dd>Type of the input space time dataset <br/> Options: <i>strds, str3ds, stvds</i> <br/> Default: <i>strds</i></dd> 
<dt><b>output</b>=<i>name</i> <b>[required]</b></dt> 
<dd>Name of the output space time dataset</dd>
</dl><h2>DESCRIPTION</h2>
<p>The purpose of <b>t.copy</b> is to create a copy of a space time dataset. The new space time dataset will be located in the current mapset, whereas the old space time dataset can be located in a different mapset as long as this mapset is in the search path.</p>
<p>If the <i>-c</i> flag is given, the maps of the old space time dataset will also be copied to the current mapset, otherwise the original maps will be simply registered in the temporal database. The new copies will have the same name as the old maps.</p> <h2>NOTES</h2>
<p>A fully qualified name for the input space-time dataset is only required if space-time datasets with the same name exist in different mapsets.</p> <h2>EXAMPLE</h2>
<p>In the North Carolina sample dataset with the separately available mapset <i>modis_lst</i> included, copy the space-time raster dataset <i>LST_Day_monthly@modis_lst</i> to the current mapset <i>user1</i>: <br/>
</p>
<pre>g.mapsets mapset=modis_lst operation=add
t.copy input=LST_Day_monthly@modis_lst type=strds output=LST_Day_monthly
</pre> <h2>SEE ALSO</h2>
<p><i></i> <i>t.rast.extract,</i> <i>t.rast3d.extract,</i> <i>t.vect.extract,</i> <i>t.info</i> <i></i></p> <h2>AUTHOR</h2>
<p>Markus Metz, mundialis</p> <h2>SOURCE CODE</h2>
<p>Available at: t.copy source code (history)</p>
<p>Latest change: Friday Feb 07 19:16:09 2025 in commit: a82a39f673b97fafcfce1604dc3e6015cb96487a</p>
<p>Main index | Temporal index | Topics index | Keywords index | Graphical index | Full index</p>
<p>© 2003-2026 GRASS Development Team, GRASS 8.5.0 Reference Manual</p>
