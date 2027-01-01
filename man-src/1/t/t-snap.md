---
title: "t.snap(1)"
name: "t-snap"
section: "1"
letter: "t"
url: "/docs/linux/man/1-t-snap/"
description: "t.snap – Snaps temporally the maps of a space time dataset."
---

<p><i></i><b>t.snap</b> - Snaps temporally the maps of a space time dataset.</p> <h2>KEYWORDS</h2>
<p>temporal, time management, snapping, time</p> <h2>SYNOPSIS</h2>
<p>t.snap t.snap --help t.snap input=name [type=name] [--help] [--verbose] [--quiet] [--ui]</p><h3>Flags:</h3><dl> 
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
<dd>Name of an existing space time dataset</dd> 
<dt><b>type</b>=<i>name</i></dt> 
<dd>Type of the input space time dataset <br/> Options: <i>strds, stvds, str3ds</i> <br/> Default: <i>strds</i></dd>
</dl><h2>DESCRIPTION</h2>
<p><i>t.snap</i> is designed to convert time instances of maps into time intervals or to create valid temporal topologies for space time datasets. Raster, 3D raster and vector space time datasets are supported with absolute and relative time.</p>
<p>This module &quot;snaps&quot; the end time of each registered map of a space time dataset to the start time of the map that is the temporal nearest neighbour in the future. Maps with equal time stamps are not modified and must be removed or modified to create a valid temporal topology. In case the last map in the space time dataset is a time instance, the granularity of the space time dataset will be used to create the time interval.</p> <h2>EXAMPLE</h2>
<p>A raster space time dataset will be create using precipitation maps for 2012 then using absolute time in a space time raster dataset using an increment of one month. At the end we snap the created time instances resulting in time intervals. <br/>
</p>
<pre># Generate data
t.create type=strds temporaltype=absolute \
         output=precipitation_monthly \
         title=&quot;Monthly precipitation&quot; \
         description=&quot;Dataset with monthly precipitation&quot;
t.register type=raster input=precipitation_monthly \
           maps=`g.list type=raster pattern=&quot;2012*precip&quot; sep=comma` \
           start=2012-01-01 increment=&quot;1 months&quot;
# please take attention to &quot;Temporal type of maps&quot; value
t.info type=strds input=precipitation_monthly
 +-------------------- Space Time Raster Dataset -----------------------------+
 |                                                                            |
 +-------------------- Basic information -------------------------------------+
 | Id: ........................ precipitation_monthly@climate_2009_2012
 | Name: ...................... precipitation_monthly
 | Mapset: .................... climate_2009_2012
 | Creator: ................... lucadelu
 | Temporal type: ............. absolute
 | Creation time: ............. 2014-11-28 15:52:30.801148
 | Modification time:.......... 2014-11-28 15:53:18.430773
 | Semantic type:.............. mean
 +-------------------- Absolute time -----------------------------------------+
 | Start time:................. 2012-01-01 00:00:00
 | End time:................... 2012-12-01 00:00:00
 | Granularity:................ 1 month
 | Temporal type of maps:...... point
 +-------------------- Spatial extent ----------------------------------------+
 | North:...................... 320000.0
 | South:...................... 10000.0
 | East:.. .................... 935000.0
 | West:....................... 120000.0
 | Top:........................ 0.0
 | Bottom:..................... 0.0
 +-------------------- Metadata information ----------------------------------+
 | Raster register table:...... raster_map_register_282454f66ff5455299526ec3c1db7362
 | North-South resolution min:. 500.0
 | North-South resolution max:. 500.0
 | East-west resolution min:... 500.0
 | East-west resolution max:... 500.0
 | Minimum value min:.......... 0.0
 | Minimum value max:.......... 95.58169
 | Maximum value min:.......... 132.413284
 | Maximum value max:.......... 356.502949
 | Aggregation type:........... None
 | Number of registered maps:.. 12
 |
 | Title:
 | Monthly precipitation
 | Description:
 | Dataset with monthly precipitation
 | Command history:
 | # 2014-11-28 15:52:30
 | t.create type=&quot;strds&quot; temporaltype=&quot;absolute&quot;
 |     output=&quot;precipitation_monthly&quot; title=&quot;Monthly precipitation&quot;
 |     description=&quot;Dataset with monthly precipitation&quot;
 | # 2014-11-28 15:53:18
 | t.register type=&quot;rast&quot; input=&quot;precipitation_monthly&quot;
 |     maps=&quot;2012_01_precip,2012_02_precip, ... ,2012_11_precip,2012_12_precip&quot;
 |     start=&quot;2012-01-01&quot; increment=&quot;1 months&quot;
 |
 +----------------------------------------------------------------------------+
# you can see that end time is not set
t.rast.list input=precipitation_monthly
name|mapset|start_time|end_time
2012_01_precip|climate_2009_2012|2012-01-01 00:00:00|None
2012_02_precip|climate_2009_2012|2012-02-01 00:00:00|None
2012_03_precip|climate_2009_2012|2012-03-01 00:00:00|None
2012_04_precip|climate_2009_2012|2012-04-01 00:00:00|None
2012_05_precip|climate_2009_2012|2012-05-01 00:00:00|None
2012_06_precip|climate_2009_2012|2012-06-01 00:00:00|None
2012_07_precip|climate_2009_2012|2012-07-01 00:00:00|None
2012_08_precip|climate_2009_2012|2012-08-01 00:00:00|None
2012_09_precip|climate_2009_2012|2012-09-01 00:00:00|None
2012_10_precip|climate_2009_2012|2012-10-01 00:00:00|None
2012_11_precip|climate_2009_2012|2012-11-01 00:00:00|None
2012_12_precip|climate_2009_2012|2012-12-01 00:00:00|None
t.snap type=strds input=precipitation_monthly
# please take attention to &quot;Temporal type of maps&quot; value again
t.info type=strds input=precipitation_monthly
 +-------------------- Space Time Raster Dataset -----------------------------+
 |                                                                            |
 +-------------------- Basic information -------------------------------------+
 | Id: ........................ precipitation_monthly@climate_2009_2012
 | Name: ...................... precipitation_monthly
 | Mapset: .................... climate_2009_2012
 | Creator: ................... lucadelu
 | Temporal type: ............. absolute
 | Creation time: ............. 2014-11-28 15:52:30.801148
 | Modification time:.......... 2014-11-28 15:54:28.739905
 | Semantic type:.............. mean
 +-------------------- Absolute time -----------------------------------------+
 | Start time:................. 2012-01-01 00:00:00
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
 | Raster register table:...... raster_map_register_282454f66ff5455299526ec3c1db7362
 | North-South resolution min:. 500.0
 | North-South resolution max:. 500.0
 | East-west resolution min:... 500.0
 | East-west resolution max:... 500.0
 | Minimum value min:.......... 0.0
 | Minimum value max:.......... 95.58169
 | Maximum value min:.......... 132.413284
 | Maximum value max:.......... 356.502949
 | Aggregation type:........... None
 | Number of registered maps:.. 12
 |
 | Title:
 | Monthly precipitation
 | Description:
 | Dataset with monthly precipitation
 | Command history:
 | # 2014-11-28 15:52:30
 | t.create type=&quot;strds&quot; temporaltype=&quot;absolute&quot;
 |     output=&quot;precipitation_monthly&quot; title=&quot;Monthly precipitation&quot;
 |     description=&quot;Dataset with monthly precipitation&quot;
 | # 2014-11-28 15:53:18
 | t.register type=&quot;rast&quot; input=&quot;precipitation_monthly&quot;
 |     maps=&quot;2012_01_precip,2012_02_precip, ... ,2012_11_precip,2012_12_precip&quot;
 |     start=&quot;2012-01-01&quot; increment=&quot;1 months&quot;
 | # 2014-11-28 15:54:28
 | t.snap type=&quot;strds&quot; input=&quot;precipitation_monthly&quot;
 |
 +----------------------------------------------------------------------------+
# now instead end time is set
t.rast.list input=precipitation_daily
2012_01_precip|climate_2009_2012|2012-01-01 00:00:00|2012-02-01 00:00:00
2012_02_precip|climate_2009_2012|2012-02-01 00:00:00|2012-03-01 00:00:00
2012_03_precip|climate_2009_2012|2012-03-01 00:00:00|2012-04-01 00:00:00
2012_04_precip|climate_2009_2012|2012-04-01 00:00:00|2012-05-01 00:00:00
2012_05_precip|climate_2009_2012|2012-05-01 00:00:00|2012-06-01 00:00:00
2012_06_precip|climate_2009_2012|2012-06-01 00:00:00|2012-07-01 00:00:00
2012_07_precip|climate_2009_2012|2012-07-01 00:00:00|2012-08-01 00:00:00
2012_08_precip|climate_2009_2012|2012-08-01 00:00:00|2012-09-01 00:00:00
2012_09_precip|climate_2009_2012|2012-09-01 00:00:00|2012-10-01 00:00:00
2012_10_precip|climate_2009_2012|2012-10-01 00:00:00|2012-11-01 00:00:00
2012_11_precip|climate_2009_2012|2012-11-01 00:00:00|2012-12-01 00:00:00
2012_12_precip|climate_2009_2012|2012-12-01 00:00:00|2013-01-01 00:00:00
</pre> <h2>SEE ALSO</h2>
<p><i></i> <i>t.shift,</i> <i>t.create,</i> <i>t.register</i> <i></i></p> <h2>AUTHOR</h2>
<p>Sören Gebbert, Thünen Institute of Climate-Smart Agriculture</p> <h2>SOURCE CODE</h2>
<p>Available at: t.snap source code (history)</p>
<p>Latest change: Thursday Dec 18 07:11:47 2025 in commit: cf870a5e49fd2643a55de543467edf5c2e61d640</p>
<p>Main index | Temporal index | Topics index | Keywords index | Graphical index | Full index</p>
<p>© 2003-2026 GRASS Development Team, GRASS 8.5.0 Reference Manual</p>
