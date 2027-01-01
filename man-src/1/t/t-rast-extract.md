---
title: "t.rast.extract(1)"
name: "t-rast-extract"
section: "1"
letter: "t"
url: "/docs/linux/man/1-t-rast-extract/"
description: "t.rast.extract – Extracts a subset of a space time raster datasets."
---

<p><i></i><b>t.rast.extract</b> - Extracts a subset of a space time raster datasets.</p> <h2>KEYWORDS</h2>
<p>temporal, extract, raster, time</p> <h2>SYNOPSIS</h2>
<p>t.rast.extract t.rast.extract --help t.rast.extract [-n] input=name [where=sql_query] [expression=string] output=name [basename=string] [suffix=name] [nprocs=integer] [--overwrite] [--help] [--verbose] [--quiet] [--ui]</p><h3>Flags:</h3><dl> 
<dt><b>-n</b></dt> 
<dd>Register Null maps</dd> 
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
<dd>Name of the input space time raster dataset</dd> 
<dt><b>where</b>=<i>sql_query</i></dt> 
<dd>WHERE conditions of SQL statement without ’where’ keyword used in the temporal GIS framework <br/> Example: start_time &gt; ’2001-01-01 12:30:00’</dd> 
<dt><b>expression</b>=<i>string</i></dt> 
<dd>r.mapcalc expression assigned to all extracted raster maps</dd> 
<dt><b>output</b>=<i>name</i> <b>[required]</b></dt> 
<dd>Name of the output space time raster dataset</dd> 
<dt><b>basename</b>=<i>string</i></dt> 
<dd>Basename of the new generated output maps <br/> A numerical suffix separated by an underscore will be attached to create a unique identifier</dd> 
<dt><b>suffix</b>=<i>name</i></dt> 
<dd>Suffix to add at basename: set ’gran’ for granularity, ’time’ for the full time format, ’num’ for numerical suffix with a specific number of digits (default %%05) <br/> Default: <i>gran</i></dd> 
<dt><b>nprocs</b>=<i>integer</i></dt> 
<dd>Number of r.mapcalc processes to run in parallel <br/> Default: <i>1</i></dd>
</dl><h2>DESCRIPTION</h2>
<p>The purpose of <b>t.rast.extract</b> is to extract a subset of a space time raster dataset and to store that subset in a different space time raster dataset. The <b>where</b> condition is used to select the subset. In addition a <i>r.mapcalc</i> sub-expression can be specified that performs operations on all maps of the selected subset. In this expression the name of the input space time raster dataset can be used as simple map name. Other STRDS than the input STRDS can not be specified, but any raster map. In case a <i>r.mapcalc</i> sub-expression is defined, the base name of the resulting raster maps must be specified. The <i>r.mapcalc</i> expression can be used to select maps as well, since by default resulting empty maps are not registered in the output space time raster dataset and removed after processing. The number of parallel GRASS processes can be specified to speed up the processing.</p>
<p>If no <i>r.mapcalc</i> expression is defined, the selected maps are simply registered in the new created output space time raster dataset to avoid data duplication.</p> <h2>NOTES</h2>
<p>The <i>r.mapcalc</i> sub-expression should not contain the left side &quot;map =&quot; of a full <i>r.mapcalc</i> expression, only the right side, eg.: <br/>
</p>
<pre>t.rast.extract input=tempmean_monthly where=&quot;start_time &gt; ’2010-01-05’&quot; output=selected_tempmean_monthly basename=new_tmean_month expression=&quot;if(tempmean_monthly &lt; 0, null(), tempmean_monthly)&quot;
</pre> <h2>EXAMPLE</h2>
<pre>t.rast.extract input=tempmean_monthly output=tempmean_monthly_later_2012 where=&quot;start_time &gt;= ’2012-01-01’&quot;
t.rast.list tempmean_monthly_later_2012
name|mapset|start_time|end_time
2012_01_tempmean|climate_2000_2012|2012-01-01 00:00:00|2012-02-01 00:00:00
2012_02_tempmean|climate_2000_2012|2012-02-01 00:00:00|2012-03-01 00:00:00
2012_03_tempmean|climate_2000_2012|2012-03-01 00:00:00|2012-04-01 00:00:00
2012_04_tempmean|climate_2000_2012|2012-04-01 00:00:00|2012-05-01 00:00:00
2012_05_tempmean|climate_2000_2012|2012-05-01 00:00:00|2012-06-01 00:00:00
2012_06_tempmean|climate_2000_2012|2012-06-01 00:00:00|2012-07-01 00:00:00
2012_07_tempmean|climate_2000_2012|2012-07-01 00:00:00|2012-08-01 00:00:00
2012_08_tempmean|climate_2000_2012|2012-08-01 00:00:00|2012-09-01 00:00:00
2012_09_tempmean|climate_2000_2012|2012-09-01 00:00:00|2012-10-01 00:00:00
2012_10_tempmean|climate_2000_2012|2012-10-01 00:00:00|2012-11-01 00:00:00
2012_11_tempmean|climate_2000_2012|2012-11-01 00:00:00|2012-12-01 00:00:00
2012_12_tempmean|climate_2000_2012|2012-12-01 00:00:00|2013-01-01 00:00:00
</pre> <h2>SEE ALSO</h2>
<p><i></i> <i>t.create,</i> <i>t.info</i> <i></i></p> <h2>AUTHOR</h2>
<p>Sören Gebbert, Thünen Institute of Climate-Smart Agriculture</p> <h2>SOURCE CODE</h2>
<p>Available at: t.rast.extract source code (history)</p>
<p>Latest change: Tuesday Jan 27 12:40:13 2026 in commit: 5e8b13d47dd4fc81efa5abefe90c34f7a8291fb9</p>
<p>Main index | Temporal index | Topics index | Keywords index | Graphical index | Full index</p>
<p>© 2003-2026 GRASS Development Team, GRASS 8.5.0 Reference Manual</p>
