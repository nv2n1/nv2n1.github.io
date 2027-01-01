---
title: "t.merge(1)"
name: "t-merge"
section: "1"
letter: "t"
url: "/docs/linux/man/1-t-merge/"
description: "t.merge – Merges several space time datasets into a single space time dataset."
---

<p><i></i><b>t.merge</b> - Merges several space time datasets into a single space time dataset.</p> <h2>KEYWORDS</h2>
<p>temporal, time management, merge, time</p> <h2>SYNOPSIS</h2>
<p>t.merge t.merge --help t.merge inputs=name[,name,...] output=name [type=name] [--overwrite] [--help] [--verbose] [--quiet] [--ui]</p><h3>Flags:</h3><dl> 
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
<dt><b>inputs</b>=<i>name[,</i><i>name</i>,...] <b>[required]</b></dt> 
<dd>Name of the input space time datasets</dd> 
<dt><b>output</b>=<i>name</i> <b>[required]</b></dt> 
<dd>Name of the output space time dataset</dd> 
<dt><b>type</b>=<i>name</i></dt> 
<dd>Type of the input space time dataset <br/> Options: <i>strds, stvds, str3ds</i> <br/> Default: <i>strds</i></dd>
</dl><h2>DESCRIPTION</h2>
<p>The <i>t.merge</i> module is designed to register the maps of several input space time datasets in a single output dataset. The datasets to merge can be either space time raster, 3D raster or vector datasets and must have the same temporal type (absolute or relative).</p>
<p>Existing space time datasets located in the current mapset can be specified as output as well. The maps from the input space time datasets will be added to the output.</p>
<p>Maps from the input space time datasets will be registered only once in the output space time dataset, hence the same maps can be registered in different input space time datasets.</p> <h2>NOTES</h2>
<p>Temporal databases stored in other mapsets can be used as long as they are in the user’s current mapset search path (managed with g.mapsets).</p> <h2>EXAMPLES</h2>
<p>In this example we will create two space time raster datasets and register two unique maps in each of it. Then we merge the two space time raster datasets together. <br/>
</p>
<pre>r.mapcalc expression=&quot;map1 = rand(0, 10)&quot;
r.mapcalc expression=&quot;map2 = rand(10, 20)&quot;
t.create type=strds temporaltype=absolute \
         output=precipitation_daily_1 \
         title=&quot;Daily precipitation&quot; \
         description=&quot;Test dataset with daily precipitation&quot;
t.register -i type=raster input=precipitation_daily_1 \
           maps=map1,map2 start=2012-08-20 increment=&quot;1 days&quot;
t.info precipitation_daily_1
 +-------------------- Space Time Raster Dataset -----------------------------+
 |                                                                            |
 +-------------------- Basic information -------------------------------------+
 | Id: ........................ precipitation_daily_1@soeren
 | Name: ...................... precipitation_daily_1
 | Mapset: .................... soeren
 | Creator: ................... soeren
 | Temporal type: ............. absolute
 | Creation time: ............. 2014-11-23 15:26:57.395355
 | Modification time:.......... 2014-11-23 15:26:57.860513
 | Semantic type:.............. mean
 +-------------------- Absolute time -----------------------------------------+
 | Start time:................. 2012-08-20 00:00:00
 | End time:................... 2012-08-22 00:00:00
 | Granularity:................ 1 day
 | Temporal type of maps:...... interval
 +-------------------- Spatial extent ----------------------------------------+
 | North:...................... 80.0
 | South:...................... 0.0
 | East:.. .................... 120.0
 | West:....................... 0.0
 | Top:........................ 0.0
 | Bottom:..................... 0.0
 +-------------------- Metadata information ----------------------------------+
 | Raster register table:...... raster_map_register_6e6efe25ee9b40e39eb31421d737439b
 | North-South resolution min:. 10.0
 | North-South resolution max:. 10.0
 | East-west resolution min:... 10.0
 | East-west resolution max:... 10.0
 | Minimum value min:.......... 0.0
 | Minimum value max:.......... 10.0
 | Maximum value min:.......... 9.0
 | Maximum value max:.......... 19.0
 | Aggregation type:........... None
 | Number of registered maps:.. 2
 |
 | Title:
 | Daily precipitation
 | Description:
 | Test dataset with daily precipitation
 | Command history:
 | # 2014-11-23 15:26:57
 | t.create type=&quot;strds&quot; temporaltype=&quot;absolute&quot;
 |     output=&quot;precipitation_daily_1&quot; title=&quot;Daily precipitation&quot;
 |     description=&quot;Test dataset with daily precipitation&quot;
 | # 2014-11-23 15:26:57
 | t.register -i type=&quot;rast&quot;
 |     input=&quot;precipitation_daily_1&quot; maps=&quot;map1,map2&quot; start=&quot;2012-08-20&quot;
 |     increment=&quot;1 days&quot;
 |
 +----------------------------------------------------------------------------+
r.mapcalc expression=&quot;map3 = rand(20, 30)&quot;
r.mapcalc expression=&quot;map4 = rand(30, 40)&quot;
t.create type=strds temporaltype=absolute \
         output=precipitation_daily_2 \
         title=&quot;Daily precipitation&quot; \
         description=&quot;Test dataset with daily precipitation&quot;
t.register -i type=raster input=precipitation_daily_2 \
           maps=map3,map4 start=2012-08-22 increment=&quot;1 days&quot;
t.info precipitation_daily_2
 +-------------------- Space Time Raster Dataset -----------------------------+
 |                                                                            |
 +-------------------- Basic information -------------------------------------+
 | Id: ........................ precipitation_daily_2@soeren
 | Name: ...................... precipitation_daily_2
 | Mapset: .................... soeren
 | Creator: ................... soeren
 | Temporal type: ............. absolute
 | Creation time: ............. 2014-11-23 15:27:20.165074
 | Modification time:.......... 2014-11-23 15:27:20.613543
 | Semantic type:.............. mean
 +-------------------- Absolute time -----------------------------------------+
 | Start time:................. 2012-08-22 00:00:00
 | End time:................... 2012-08-24 00:00:00
 | Granularity:................ 1 day
 | Temporal type of maps:...... interval
 +-------------------- Spatial extent ----------------------------------------+
 | North:...................... 80.0
 | South:...................... 0.0
 | East:.. .................... 120.0
 | West:....................... 0.0
 | Top:........................ 0.0
 | Bottom:..................... 0.0
 +-------------------- Metadata information ----------------------------------+
 | Raster register table:...... raster_map_register_04eaede279b2476a80c2683254232f84
 | North-South resolution min:. 10.0
 | North-South resolution max:. 10.0
 | East-west resolution min:... 10.0
 | East-west resolution max:... 10.0
 | Minimum value min:.......... 20.0
 | Minimum value max:.......... 30.0
 | Maximum value min:.......... 29.0
 | Maximum value max:.......... 39.0
 | Aggregation type:........... None
 | Number of registered maps:.. 2
 |
 | Title:
 | Daily precipitation
 | Description:
 | Test dataset with daily precipitation
 | Command history:
 | # 2014-11-23 15:27:20
 | t.create type=&quot;strds&quot; temporaltype=&quot;absolute&quot;
 |     output=&quot;precipitation_daily_2&quot; title=&quot;Daily precipitation&quot;
 |     description=&quot;Test dataset with daily precipitation&quot;
 | # 2014-11-23 15:27:20
 | t.register -i type=&quot;rast&quot;
 |     input=&quot;precipitation_daily_2&quot; maps=&quot;map3,map4&quot; start=&quot;2012-08-22&quot;
 |     increment=&quot;1 days&quot;
 |
 +----------------------------------------------------------------------------+
t.merge input=precipitation_daily_1,precipitation_daily_2 \
        output=precipitation_daily_3
t.info precipitation_daily_3
 +-------------------- Space Time Raster Dataset -----------------------------+
 |                                                                            |
 +-------------------- Basic information -------------------------------------+
 | Id: ........................ precipitation_daily_3@soeren
 | Name: ...................... precipitation_daily_3
 | Mapset: .................... soeren
 | Creator: ................... soeren
 | Temporal type: ............. absolute
 | Creation time: ............. 2014-11-23 15:27:44.069272
 | Modification time:.......... 2014-11-23 15:27:44.088930
 | Semantic type:.............. mean
 +-------------------- Absolute time -----------------------------------------+
 | Start time:................. 2012-08-20 00:00:00
 | End time:................... 2012-08-24 00:00:00
 | Granularity:................ 1 day
 | Temporal type of maps:...... interval
 +-------------------- Spatial extent ----------------------------------------+
 | North:...................... 80.0
 | South:...................... 0.0
 | East:.. .................... 120.0
 | West:....................... 0.0
 | Top:........................ 0.0
 | Bottom:..................... 0.0
 +-------------------- Metadata information ----------------------------------+
 | Raster register table:...... raster_map_register_33715c8c849a43fbb9bce02e1f28ff5a
 | North-South resolution min:. 10.0
 | North-South resolution max:. 10.0
 | East-west resolution min:... 10.0
 | East-west resolution max:... 10.0
 | Minimum value min:.......... 0.0
 | Minimum value max:.......... 30.0
 | Maximum value min:.......... 9.0
 | Maximum value max:.......... 39.0
 | Aggregation type:........... None
 | Number of registered maps:.. 4
 |
 | Title:
 | Merged space time dataset
 | Description:
 | Merged space time dataset
 | Command history:
 | # 2014-11-23 15:27:44
 | t.merge
 |     input=&quot;precipitation_daily_1,precipitation_daily_2&quot;
 |     output=&quot;precipitation_daily_3&quot;
 |
 +----------------------------------------------------------------------------+
</pre> <h2>SEE ALSO</h2>
<p><i></i> <i>t.create,</i> <i>t.support,</i> <i>t.register</i> <i></i></p> <h2>AUTHOR</h2>
<p>Sören Gebbert, Thünen Institute of Climate-Smart Agriculture</p> <h2>SOURCE CODE</h2>
<p>Available at: t.merge source code (history)</p>
<p>Latest change: Thursday Dec 18 07:11:47 2025 in commit: cf870a5e49fd2643a55de543467edf5c2e61d640</p>
<p>Main index | Temporal index | Topics index | Keywords index | Graphical index | Full index</p>
<p>© 2003-2026 GRASS Development Team, GRASS 8.5.0 Reference Manual</p>
