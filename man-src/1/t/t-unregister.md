---
title: "t.unregister(1)"
name: "t-unregister"
section: "1"
letter: "t"
url: "/docs/linux/man/1-t-unregister/"
description: "t.unregister – Unregisters raster, vector and raster3d maps from the temporal database or a specific space time dataset."
---

<p><i></i><b>t.unregister</b> - Unregisters raster, vector and raster3d maps from the temporal database or a specific space time dataset.</p> <h2>KEYWORDS</h2>
<p>temporal, map management, unregister, time</p> <h2>SYNOPSIS</h2>
<p>t.unregister t.unregister --help t.unregister [input=name] [file=name] [type=name] [maps=name[,name,...]] [--help] [--verbose] [--quiet] [--ui]</p><h3>Flags:</h3><dl> 
<dt><b>--help</b></dt> 
<dd>Print usage summary</dd> 
<dt><b>--verbose</b></dt> 
<dd>Verbose module output</dd> 
<dt><b>--quiet</b></dt> 
<dd>Quiet module output</dd> 
<dt><b>--ui</b></dt> 
<dd>Force launching GUI dialog</dd>
</dl><h3>Parameters:</h3><dl> 
<dt><b>input</b>=<i>name</i></dt> 
<dd>Name of the input space time dataset</dd> 
<dt><b>file</b>=<i>name</i></dt> 
<dd>Input file with map names, one per line</dd> 
<dt><b>type</b>=<i>name</i></dt> 
<dd>Type of the input map <br/> Options: <i>raster, vector, raster_3d</i> <br/> Default: <i>raster</i></dd> 
<dt><b>maps</b>=<i>name[,</i><i>name</i>,...]</dt> 
<dd>Name(s) of existing raster, vector or raster3d map(s) to unregister</dd>
</dl><h2>DESCRIPTION</h2>
<p>The <i>t.unregister</i> module is designed to unregister raster, 3D raster and vector map layers from space time datasets and the temporal database.</p>
<p>Map layer that should be unregistered from the temporal database can be specified as a list of comma separated map names or using a text file, that contains one map layer name per line. By default the map type that should be unregistered is set to raster. The option<i>type</i> must be used to specify 3D raster or vector map layer types.</p> <h2>INPUT FILE FORMAT</h2>
<p>Specification of map names: <br/>
</p>
<pre>a1
a2
a3
a4
a5
a6
</pre> <h3>NOTE</h3>
<p>In case the <i>input</i> option is used to specify a space time dataset the maps are only unregistered from the space time dataset, but not from the temporal database. The reason is that maps can be registered in multiple space time datasets and there is a need to unregister them from a specific STDS without affecting other STDS.</p> <h2>EXAMPLE</h2>
<p>In this example a precipitation map it is registered into temperature dataset, so the wrong map will be unregister. <br/>
</p>
<pre>t.register -i type=raster input=tempmean_monthly@climate_2009_2012 \
    maps=2012_01_precip \
    start=&quot;2013-01-01&quot; increment=&quot;1 month&quot;
# We unregister raster map 2012_01_precip from a space time dataset,
# the raster maps are still present in the temporal database
t.unregister type=raster input=tempmean_monthly@climate_2009_2012 maps=2012_01_precip
# We unregister raster map 2012_01_precip from the temporal database, hence
# the time stamps are removed
t.unregister type=raster maps=2012_01_precip
</pre> <h2>SEE ALSO</h2>
<p><i></i> <i>t.create,</i> <i>t.info</i> <i></i></p> <h2>AUTHOR</h2>
<p>Sören Gebbert, Thünen Institute of Climate-Smart Agriculture</p> <h2>SOURCE CODE</h2>
<p>Available at: t.unregister source code (history)</p>
<p>Latest change: Tuesday Feb 25 01:48:02 2025 in commit: 9013c3d897d7f4debcc23031c88eb6d3e7d1cc57</p>
<p>Main index | Temporal index | Topics index | Keywords index | Graphical index | Full index</p>
<p>© 2003-2026 GRASS Development Team, GRASS 8.5.0 Reference Manual</p>
