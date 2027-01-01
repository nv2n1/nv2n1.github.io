---
title: "t.remove(1)"
name: "t-remove"
section: "1"
letter: "t"
url: "/docs/linux/man/1-t-remove/"
description: "t.remove – Removes space time datasets from temporal database."
---

<p><i></i><b>t.remove</b> - Removes space time datasets from temporal database.</p> <h2>KEYWORDS</h2>
<p>temporal, map management, remove, time</p> <h2>SYNOPSIS</h2>
<p>t.remove t.remove --help t.remove [-rfd] [inputs=name[,name,...]] [type=string] [file=name] [--help] [--verbose] [--quiet] [--ui]</p><h3>Flags:</h3><dl> 
<dt><b>-r</b></dt> 
<dd>Remove stds and unregister maps from temporal database</dd> 
<dt><b>-f</b></dt> 
<dd>Force removal (required for actual deletion of files)</dd> 
<dt><b>-d</b></dt> 
<dd>Remove stds, unregister maps from temporal database and delete them from mapset</dd> 
<dt><b>--help</b></dt> 
<dd>Print usage summary</dd> 
<dt><b>--verbose</b></dt> 
<dd>Verbose module output</dd> 
<dt><b>--quiet</b></dt> 
<dd>Quiet module output</dd> 
<dt><b>--ui</b></dt> 
<dd>Force launching GUI dialog</dd>
</dl><h3>Parameters:</h3><dl> 
<dt><b>inputs</b>=<i>name[,</i><i>name</i>,...]</dt> 
<dd>Name of the input space time datasets</dd> 
<dt><b>type</b>=<i>string</i></dt> 
<dd>Type of the space time dataset, default is strds <br/> Options: <i>strds, str3ds, stvds</i> <br/> Default: <i>strds</i></dd> 
<dt><b>file</b>=<i>name</i></dt> 
<dd>Input file with dataset names, one per line</dd>
</dl><h2>DESCRIPTION</h2>
<p>The module <i>t.remove</i> removes space time datasets (STRDS, STR3DS, STVDS) from the temporal database. In other words, by default it deletes the relevant database entries. It can also unregister maps from temporal database using the recursive mode <b>-r</b> (recursive).</p>
<p>Optionally, also the raster, 3D raster and vector maps of the space time datasets can be removed from the current mapset using the <b>-d</b> (delete) flag. All removals only work if <b>-f</b> (force) flag is used.</p> <h2>EXAMPLE</h2>
<p>In this example a space time raster dataset (STRDS) named <b>precip_months_sum</b> will be created using a subset of the monthly precipitation raster maps from the North Carolina climate sample data set. <br/> In order to be able to show the case of recursive removal without deleting the original sample data, we generate new data by means of computing yearly precipitation sums. Eventually, all newly produced data (STRDS and raster maps) are removed: <br/>
</p>
<pre># Create new and empty STRDS
t.create output=precip_months_sum semantictype=mean \
  title=&quot;Monthly sum of precipitation&quot; \
  description=&quot;Monthly sum of precipitation for the \
  North Carolina sample data&quot;
# Register maps from sample dataset (selecting a subset with g.list)
t.register -i type=raster input=precip_months_sum \
  maps=$(g.list type=raster pattern=&quot;201*_precip&quot; separator=comma) \
  start=&quot;2010-01-01&quot; increment=&quot;1 months&quot;
# Create some new data by aggregating with 1 years granularity
t.rast.aggregate input=precip_months_sum \
  output=precip_years_sum basename=precip_years_sum \
  granularity=&quot;1 years&quot; method=sum
# Remove all newly produced data:
# a) the aggregated STRDS with 1 years granularity along with its raster maps
t.remove -df type=strds input=precip_years_sum
# b) the STRDS with 1 months granularity, but not the original sample data
t.remove -f type=strds input=precip_months_sum
</pre> <h2>SEE ALSO</h2>
<p><i></i> <i>t.create,</i> <i>t.info,</i> <i>t.register</i> <i></i></p> <h2>AUTHOR</h2>
<p>Sören Gebbert, Thünen Institute of Climate-Smart Agriculture</p> <h2>SOURCE CODE</h2>
<p>Available at: t.remove source code (history)</p>
<p>Latest change: Thursday Dec 18 07:11:47 2025 in commit: cf870a5e49fd2643a55de543467edf5c2e61d640</p>
<p>Main index | Temporal index | Topics index | Keywords index | Graphical index | Full index</p>
<p>© 2003-2026 GRASS Development Team, GRASS 8.5.0 Reference Manual</p>
