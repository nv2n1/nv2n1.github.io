---
title: "t.list(1)"
name: "t-list"
section: "1"
letter: "t"
url: "/docs/linux/man/1-t-list/"
description: "t.list – Lists space time datasets and maps registered in the temporal database."
---

<p><i></i><b>t.list</b> - Lists space time datasets and maps registered in the temporal database.</p> <h2>KEYWORDS</h2>
<p>temporal, map management, list, time</p> <h2>SYNOPSIS</h2>
<p>t.list t.list --help t.list [-c] [type=string] [temporaltype=name[,name,...]] [order=string[,string,...]] [columns=string[,string,...]] [where=sql_query] [separator=character] [output=name] [--overwrite] [--help] [--verbose] [--quiet] [--ui]</p><h3>Flags:</h3><dl> 
<dt><b>-c</b></dt> 
<dd>Print the column names as first row</dd> 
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
<dt><b>type</b>=<i>string</i></dt> 
<dd>Type of the space time dataset or map, default is strds <br/> Options: <i>strds, str3ds, stvds, raster, raster_3d, vector</i> <br/> Default: <i>strds</i></dd> 
<dt><b>temporaltype</b>=<i>name[,</i><i>name</i>,...]</dt> 
<dd>The temporal type of the space time dataset <br/> Options: <i>absolute, relative</i> <br/> Default: <i>absolute,relative</i></dd> 
<dt><b>order</b>=<i>string[,</i><i>string</i>,...]</dt> 
<dd>Sort the space time dataset by category <br/> Columns number_of_maps and granularity only available for space time datasets <br/> Options: <i>id, name, semantic_label, creator, mapset, number_of_maps, creation_time, start_time, end_time, interval, north, south, west, east, granularity</i> <br/> Default: <i>id</i></dd> 
<dt><b>columns</b>=<i>string[,</i><i>string</i>,...]</dt> 
<dd>Columns to be printed to stdout <br/> Columns number_of_maps and granularity only available for space time datasets <br/> Options: <i>id, name, semantic_label, creator, mapset, number_of_maps, creation_time, start_time, end_time, north, south, west, east, granularity, all</i> <br/> Default: <i>id</i></dd> 
<dt><b>where</b>=<i>sql_query</i></dt> 
<dd>WHERE conditions of SQL statement without ’where’ keyword used in the temporal GIS framework <br/> Example: start_time &gt; ’2001-01-01 12:30:00’</dd> 
<dt><b>separator</b>=<i>character</i></dt> 
<dd>Field separator character between the output columns <br/> Special characters: pipe, comma, space, tab, newline <br/> Default: <i>pipe</i></dd> 
<dt><b>output</b>=<i>name</i></dt> 
<dd>Name for output file</dd>
</dl><h2>DESCRIPTION</h2>
<p><i>t.list</i> lists any dataset that is registered in the temporal database. Datasets are raster, 3D raster and vector maps as well as their corresponding space time datasets (STRDS, STR3DS and STVDS). The type of the dataset can be specified using the <i>type</i> option, default is STRDS. By default all datasets with relative and absolute time are listed. However, the user has the ability to specify a single temporal type with the <i>temporaltype</i> option. The user can define the columns that should be printed for each dataset and the order of the datasets. In addition a SQL WHERE statement can be specified to select a subset of the requested datasets.</p> <h2>NOTES</h2>
<p>The SQL <i>where</i> and <i>sort</i> expression will be applied for each temporal database that was found in accessible mapsets. Hence sorting works only on mapset basis.</p>
<p>Temporal databases stored in other mapsets can be used as long as they are in the user’s current mapset search path (managed with g.mapsets).</p> <h2>EXAMPLES</h2>
<p>Obtain the list of space time raster dataset(s): <br/>
</p>
<pre>t.list strds
----------------------------------------------
Space time raster datasets with absolute time available in mapset &lt;climate_2000_2012&gt;:
tempmean_monthly@climate_2000_2012
</pre>
<p>Obtain the list of space time raster datasets in a specific mapset (Note that the target mapset must be in the user’s search path): <br/>
</p>
<pre># strds in PERMANENT
t.list strds where=&quot;mapset = ’PERMANENT’&quot;
----------------------------------------------
# strds in climate_2000_2012
t.list strds where=&quot;mapset = ’climate_2000_2012’&quot;
----------------------------------------------
Space time raster datasets with absolute time available in mapset &lt;climate_2000_2012&gt;:
precip_abs@climate_2000_2012
precipitation@climate_2000_2012
tempmean@climate_2000_2012
</pre>
<p>The <i>where</i> option can also be used to list the stds with a certain pattern in their name, i.e. as the pattern option in g.list. <br/>
</p>
<pre># strds whose name start with &quot;precip&quot;
t.list type=strds where=&quot;name LIKE ’precip%’&quot;
----------------------------------------------
Space time raster datasets with absolute time available in mapset &lt;climate_1970_2012&gt;:
precip_abs@climate_1970_2012
precipitation@climate_1970_2012
</pre>
<p>The user can also obtain the list of time stamped raster maps. These maps might be registered in strds or not. The output of the following command can vary according to the accessible mapsets specified through g.mapsets. <br/>
</p>
<pre>t.list raster
Time stamped raster maps with absolute time available in mapset &lt;climate_2000_2012&gt;:
2009_01_tempmean@climate_2000_2012
2009_02_tempmean@climate_2000_2012
2009_03_tempmean@climate_2000_2012
...
2012_10_tempmean@climate_2000_2012
2012_11_tempmean@climate_2000_2012
2012_12_tempmean@climate_2000_2012
</pre> <h2>SEE ALSO</h2>
<p><i></i> <i>g.list,</i> <i>t.create,</i> <i>t.info,</i> <i>t.rast.list,</i> <i>t.rast3d.list,</i> <i>t.vect.list</i> <i></i></p> <h2>AUTHOR</h2>
<p>Sören Gebbert, Thünen Institute of Climate-Smart Agriculture</p> <h2>SOURCE CODE</h2>
<p>Available at: t.list source code (history)</p>
<p>Latest change: Monday Nov 03 07:16:48 2025 in commit: c96796774942e46bbababcd652d3986d4e295665</p>
<p>Main index | Temporal index | Topics index | Keywords index | Graphical index | Full index</p>
<p>© 2003-2026 GRASS Development Team, GRASS 8.5.0 Reference Manual</p>
