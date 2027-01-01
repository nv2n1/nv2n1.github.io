---
title: "t.rast.neighbors(1)"
name: "t-rast-neighbors"
section: "1"
letter: "t"
url: "/docs/linux/man/1-t-rast-neighbors/"
description: "t.rast.neighbors – Performs a neighborhood analysis for each map in a space time raster dataset."
---

<p><i></i><b>t.rast.neighbors</b> - Performs a neighborhood analysis for each map in a space time raster dataset.</p> <h2>KEYWORDS</h2>
<p>temporal, aggregation, raster, time</p> <h2>SYNOPSIS</h2>
<p>t.rast.neighbors t.rast.neighbors --help t.rast.neighbors [-cenr] input=name output=name [where=sql_query] [region_relation=string] [selection=name] [size=integer] method=string [weighting_function=string] [weighting_factor=float] [weight=name] [quantile=float[,float,...]] basename=string [suffix=name] [semantic_labels=string] [nprocs=integer] [--overwrite] [--help] [--verbose] [--quiet] [--ui]</p><h3>Flags:</h3><dl> 
<dt><b>-c</b></dt> 
<dd>Use circular neighborhood</dd> 
<dt><b>-e</b></dt> 
<dd>Extend existing space time raster dataset</dd> 
<dt><b>-n</b></dt> 
<dd>Register Null maps</dd> 
<dt><b>-r</b></dt> 
<dd>Ignore the current region settings and use the raster map regions</dd> 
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
<dt><b>output</b>=<i>name</i> <b>[required]</b></dt> 
<dd>Name of the output space time raster dataset</dd> 
<dt><b>where</b>=<i>sql_query</i></dt> 
<dd>WHERE conditions of SQL statement without ’where’ keyword used in the temporal GIS framework <br/> Example: start_time &gt; ’2001-01-01 12:30:00’</dd> 
<dt><b>region_relation</b>=<i>string</i></dt> 
<dd>Process only maps with this spatial relation to the current computational region <br/> Options: <i>overlaps, contains, is_contained</i></dd> 
<dt><b>selection</b>=<i>name</i></dt> 
<dd>Name of an input raster map to select the cells which should be processed</dd> 
<dt><b>size</b>=<i>integer</i></dt> 
<dd>Neighborhood size <br/> Default: <i>3</i></dd> 
<dt><b>method</b>=<i>string</i> <b>[required]</b></dt> 
<dd>Aggregate operation to be performed on the raster maps <br/> Options: <i>average, median, mode, minimum, maximum, range, stddev, sum, count, variance, diversity, interspersion, quart1, quart3, perc90, quantile</i> <br/> Default: <i>average</i></dd> 
<dt><b>weighting_function</b>=<i>string</i></dt> 
<dd>Weighting function <br/> Options: <i>none, gaussian, exponential, file</i> <br/> Default: <i>none</i> <br/> <b>none</b>: No weighting <br/> <b>gaussian</b>: Gaussian weighting function <br/> <b>exponential</b>: Exponential weighting function <br/> <b>file</b>: File with a custom weighting matrix</dd> 
<dt><b>weighting_factor</b>=<i>float</i></dt> 
<dd>Factor used in the selected weighting function (ignored for weighting_function=none and file)</dd> 
<dt><b>weight</b>=<i>name</i></dt> 
<dd>Text file containing weights</dd> 
<dt><b>quantile</b>=<i>float[,</i><i>float</i>,...]</dt> 
<dd>Quantile to calculate for method=quantile <br/> Options: <i>0.0-1.0</i></dd> 
<dt><b>basename</b>=<i>string</i> <b>[required]</b></dt> 
<dd>Basename of the new generated output maps <br/> A numerical suffix separated by an underscore will be attached to create a unique identifier</dd> 
<dt><b>suffix</b>=<i>name</i></dt> 
<dd>Suffix to add at basename: set ’gran’ for granularity, ’time’ for the full time format, ’num’ for numerical suffix with a specific number of digits (default %%05) <br/> Default: <i>gran</i></dd> 
<dt><b>semantic_labels</b>=<i>string</i></dt> 
<dd>Set semantic labels <br/> Options: <i>input, method</i> <br/> Default: <i>input</i> <br/> <b>input</b>: copy semantic labels from input to output <br/> <b>method</b>: append method name to input label if existing, otherwise use method name</dd> 
<dt><b>nprocs</b>=<i>integer</i></dt> 
<dd>Number of r.neighbor processes to run in parallel <br/> Default: <i>1</i></dd>
</dl><h2>DESCRIPTION</h2>
<p><i>t.rast.neighbors</i> performs r.neighbors computations on the maps of a space time raster dataset (STRDS). This module supports the options that are available in r.neighbors.</p>
<p>The user must provide an input and an output space time raster dataset and the basename of the resulting raster maps. The resulting STRDS will have the same temporal resolution as the input dataset. With the <b>-e</b> flag, resulting maps can be registered in an existing STRDS, that e.g. may have been created with a previous run of <i>t.rast.neighbors</i>. All maps will be processed using the current region settings unless the <b>-r</b> flag is selected. In the latter case, the computaional region is set to each raster map selected from the input STRDS.</p>
<p>The user can select a subset of the input space time raster dataset for processing using a SQL WHERE statement or using the <b>region_relation</b> for spatial selection of raster maps. For the spatial map selection the current computational region is used, even when the <b>-r</b> flag is given. The number of CPU’s to be used for parallel processing can be specified with the <i>nprocs</i> option to speedup the computation on multi-core system.</p>
<p>Semantic labels are needed to relate output raster maps to input raster maps. E.g. with <i>method=stddev</i>, the user needs to know the spatial extent, the time stamp and the semantic label to determine which stddev map corresponds to which input map.</p> <h2>EXAMPLE</h2>
<p>To smooth the maps contained in a space time dataset run: <br/>
</p>
<pre>t.rast.neighbors input=tempmean_monthly output=smooth_tempmean_monthly \
                 basename=tmean_smooth size=5 method=average nprocs=4
# show some info about the new space time dataset
t.info smooth_tempmean_monthly
 +-------------------- Space Time Raster Dataset -----------------------------+
 |                                                                            |
 +-------------------- Basic information -------------------------------------+
 | Id: ........................ smooth_tempmean_monthly@climate_2000_2012
 | Name: ...................... smooth_tempmean_monthly
 | Mapset: .................... climate_2000_2012
 | Creator: ................... lucadelu
 | Temporal type: ............. absolute
 | Creation time: ............. 2014-11-27 11:41:36.444579
 | Modification time:.......... 2014-11-27 11:41:39.978232
 | Semantic type:.............. mean
 +-------------------- Absolute time -----------------------------------------+
 | Start time:................. 2009-01-01 00:00:00
 | End time:................... 2013-01-01 00:00:00
 | Granularity:................ 1 month
 | Temporal type of maps:...... interval
 +-------------------- Spatial extent ----------------------------------------+
 | North:...................... 320000.0
 | South:...................... 10000.0
 | East:.. .................... 935000.0
 | West:....................... 120000.0
 | Top:........................ 0.0
 | Bottom:..................... 0.0
 +-------------------- Metadata information ----------------------------------+
 | Raster register table:...... raster_map_register_ea1c9a83524e41a784d72744b08c6107
 | North-South resolution min:. 500.0
 | North-South resolution max:. 500.0
 | East-west resolution min:... 500.0
 | East-west resolution max:... 500.0
 | Minimum value min:.......... -6.428905
 | Minimum value max:.......... 18.867296
 | Maximum value min:.......... 4.247691
 | Maximum value max:.......... 28.767953
 | Aggregation type:........... None
 | Number of registered maps:.. 48
 |
 | Title:
 | Monthly precipitation
 | Description:
 | Dataset with monthly precipitation
 | Command history:
 | # 2014-11-27 11:41:36
 | t.rast.neighbors input=&quot;tempmean_monthly&quot;
 |     output=&quot;smooth_tempmean_monthly&quot; basename=&quot;tmean_smooth&quot; size=&quot;5&quot;
 |     method=&quot;average&quot; nprocs=&quot;4&quot;
 |
 +----------------------------------------------------------------------------+
# now compare the values between the original and the smoothed dataset
t.rast.list input=smooth_tempmean_monthly columns=name,start_time,min,max
name|start_time|min|max
tmean_smooth_1|2009-01-01 00:00:00|-3.361714|7.409861
tmean_smooth_2|2009-02-01 00:00:00|-1.820261|7.986794
tmean_smooth_3|2009-03-01 00:00:00|2.912971|11.799684
...
tmean_smooth_46|2012-10-01 00:00:00|9.38767|18.709297
tmean_smooth_47|2012-11-01 00:00:00|1.785653|10.911189
tmean_smooth_48|2012-12-01 00:00:00|1.784212|11.983857
t.rast.list input=tempmean_monthly columns=name,start_time,min,max
name|start_time|min|max
2009_01_tempmean|2009-01-01 00:00:00|-3.380823|7.426054
2009_02_tempmean|2009-02-01 00:00:00|-1.820261|8.006386
2009_03_tempmean|2009-03-01 00:00:00|2.656992|11.819274
...
2012_10_tempmean|2012-10-01 00:00:00|9.070884|18.709297
2012_11_tempmean|2012-11-01 00:00:00|1.785653|10.911189
2012_12_tempmean|2012-12-01 00:00:00|1.761019|11.983857
</pre> <h2>SEE ALSO</h2>
<p><i></i> <i>r.neighbors,</i> <i>t.rast.aggregate.ds,</i> <i>t.rast.extract,</i> <i>t.info,</i> <i>g.region,</i> <i>r.mask</i> <i></i></p> <h2>AUTHOR</h2>
<p>Sören Gebbert, Thünen Institute of Climate-Smart Agriculture</p> <h2>SOURCE CODE</h2>
<p>Available at: t.rast.neighbors source code (history)</p>
<p>Latest change: Tuesday Jan 27 12:40:13 2026 in commit: 5e8b13d47dd4fc81efa5abefe90c34f7a8291fb9</p>
<p>Main index | Temporal index | Topics index | Keywords index | Graphical index | Full index</p>
<p>© 2003-2026 GRASS Development Team, GRASS 8.5.0 Reference Manual</p>
