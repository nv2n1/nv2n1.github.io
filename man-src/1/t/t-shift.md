---
title: "t.shift(1)"
name: "t-shift"
section: "1"
letter: "t"
url: "/docs/linux/man/1-t-shift/"
description: "t.shift – Shifts temporally the maps of a space time dataset."
---

<p><i></i><b>t.shift</b> - Shifts temporally the maps of a space time dataset.</p> <h2>KEYWORDS</h2>
<p>temporal, time management, shift, time</p> <h2>SYNOPSIS</h2>
<p>t.shift t.shift --help t.shift input=name [type=name] granularity=string [--help] [--verbose] [--quiet] [--ui]</p><h3>Flags:</h3><dl> 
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
<dt><b>granularity</b>=<i>string</i> <b>[required]</b></dt> 
<dd>Shift granularity <br/> Format absolute time: &quot;x years, x months, x weeks, x days, x hours, x minutes, x seconds&quot;, relative time is of type integer</dd>
</dl><h2>DESCRIPTION</h2>
<p><i>t.shift</i> is designed to temporally shift all registered maps in a space time dataset with a user defined granularity. Raster, 3D raster and vector space time datasets are supported.</p>
<p>The format of the absolute time granularity is &quot;number unit&quot;. Number is an integer, unit is the temporal unit that can be one of year(s), month(s), week(s), day(s), hour(s), minute(s) or second(s).</p>
<p>The granularity in case of relative time is an integer. The temporal unit is the unit of the space time dataset and can not be modified.</p> <h2>NOTES</h2>
<p>Be careful when shifting space time datasets with absolute time. The temporal granularity may change if you shift a space time dataset with a unit that is different from the space time dataset granularity. Be aware that the shifting with months and years may result in incorrect days per month. Shifting the date 20012-03-31 with a granularity of one month will result in 2012-04-31 which is incorrect. In this case an error will raise and the shifting will not performed for the whole dataset.</p>
<p>You can use the extraction module to shift only a subset of maps from a space time dataset. Be aware that the shifting of maps affect all space time datasets in which they are registered.</p> <h2>EXAMPLE</h2>
<p>We create 6 raster maps and register them in a space time raster dataset using an increment of one day. Then we shift the time intervals with a granularity of 12 hours. <br/>
</p>
<pre>r.mapcalc expression=&quot;prec_1 = rand(0, 550)&quot;
r.mapcalc expression=&quot;prec_2 = rand(0, 450)&quot;
r.mapcalc expression=&quot;prec_3 = rand(0, 320)&quot;
r.mapcalc expression=&quot;prec_4 = rand(0, 510)&quot;
r.mapcalc expression=&quot;prec_5 = rand(0, 300)&quot;
r.mapcalc expression=&quot;prec_6 = rand(0, 650)&quot;
t.create type=strds temporaltype=absolute \
         output=precipitation_daily \
         title=&quot;Daily precipitation&quot; \
         description=&quot;Test dataset with daily precipitation&quot;
t.register -i type=raster input=precipitation_daily \
           maps=prec_1,prec_2,prec_3,prec_4,prec_5,prec_6 \
           start=2012-01-01 increment=&quot;1 day&quot;
t.info type=strds input=precipitation_daily
 +-------------------- Space Time Raster Dataset -----------------------------+
 |                                                                            |
 +-------------------- Basic information -------------------------------------+
 | Id: ........................ precipitation_daily@PERMANENT
 | Name: ...................... precipitation_daily
 | Mapset: .................... PERMANENT
 | Creator: ................... soeren
 | Temporal type: ............. absolute
 | Creation time: ............. 2014-11-23 19:20:26.004855
 | Modification time:.......... 2014-11-23 19:20:26.471536
 | Semantic type:.............. mean
 +-------------------- Absolute time -----------------------------------------+
 | Start time:................. 2012-01-01 00:00:00
 | End time:................... 2012-01-07 00:00:00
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
 | Raster register table:...... raster_map_register_882043e9afaa4e60b845aceb1a1fee2c
 | North-South resolution min:. 10.0
 | North-South resolution max:. 10.0
 | East-west resolution min:... 10.0
 | East-west resolution max:... 10.0
 | Minimum value min:.......... 0.0
 | Minimum value max:.......... 16.0
 | Maximum value min:.......... 297.0
 | Maximum value max:.......... 647.0
 | Aggregation type:........... None
 | Number of registered maps:.. 6
 |
 | Title:
 | Daily precipitation
 | Description:
 | Test dataset with daily precipitation
 | Command history:
 | # 2014-11-23 19:20:26
 | t.create type=&quot;strds&quot; temporaltype=&quot;absolute&quot;
 |     output=&quot;precipitation_daily&quot; title=&quot;Daily precipitation&quot;
 |     description=&quot;Test dataset with daily precipitation&quot;
 | # 2014-11-23 19:20:26
 | t.register -i type=&quot;rast&quot; input=&quot;precipitation_daily&quot;
 |     maps=&quot;prec_1,prec_2,prec_3,prec_4,prec_5,prec_6&quot; start=&quot;2012-01-01&quot;
 |     increment=&quot;1 day&quot;
 |
 +----------------------------------------------------------------------------+
t.rast.list input=precipitation_daily
name|mapset|start_time|end_time
prec_1|PERMANENT|2012-01-01 00:00:00|2012-01-02 00:00:00
prec_2|PERMANENT|2012-01-02 00:00:00|2012-01-03 00:00:00
prec_3|PERMANENT|2012-01-03 00:00:00|2012-01-04 00:00:00
prec_4|PERMANENT|2012-01-04 00:00:00|2012-01-05 00:00:00
prec_5|PERMANENT|2012-01-05 00:00:00|2012-01-06 00:00:00
prec_6|PERMANENT|2012-01-06 00:00:00|2012-01-07 00:00:00
t.shift type=strds input=precipitation_daily granularity=&quot;12 hours&quot;
t.info type=strds input=precipitation_daily
 +-------------------- Space Time Raster Dataset -----------------------------+
 |                                                                            |
 +-------------------- Basic information -------------------------------------+
 | Id: ........................ precipitation_daily@PERMANENT
 | Name: ...................... precipitation_daily
 | Mapset: .................... PERMANENT
 | Creator: ................... soeren
 | Temporal type: ............. absolute
 | Creation time: ............. 2014-11-23 19:20:26.004855
 | Modification time:.......... 2014-11-23 19:21:08.240018
 | Semantic type:.............. mean
 +-------------------- Absolute time -----------------------------------------+
 | Start time:................. 2012-01-01 12:00:00
 | End time:................... 2012-01-07 12:00:00
 | Granularity:................ 24 hours
 | Temporal type of maps:...... interval
 +-------------------- Spatial extent ----------------------------------------+
 | North:...................... 80.0
 | South:...................... 0.0
 | East:.. .................... 120.0
 | West:....................... 0.0
 | Top:........................ 0.0
 | Bottom:..................... 0.0
 +-------------------- Metadata information ----------------------------------+
 | Raster register table:...... raster_map_register_882043e9afaa4e60b845aceb1a1fee2c
 | North-South resolution min:. 10.0
 | North-South resolution max:. 10.0
 | East-west resolution min:... 10.0
 | East-west resolution max:... 10.0
 | Minimum value min:.......... 0.0
 | Minimum value max:.......... 16.0
 | Maximum value min:.......... 297.0
 | Maximum value max:.......... 647.0
 | Aggregation type:........... None
 | Number of registered maps:.. 6
 |
 | Title:
 | Daily precipitation
 | Description:
 | Test dataset with daily precipitation
 | Command history:
 | # 2014-11-23 19:20:26
 | t.create type=&quot;strds&quot; temporaltype=&quot;absolute&quot;
 |     output=&quot;precipitation_daily&quot; title=&quot;Daily precipitation&quot;
 |     description=&quot;Test dataset with daily precipitation&quot;
 | # 2014-11-23 19:20:26
 | t.register -i type=&quot;rast&quot; input=&quot;precipitation_daily&quot;
 |     maps=&quot;prec_1,prec_2,prec_3,prec_4,prec_5,prec_6&quot; start=&quot;2012-01-01&quot;
 |     increment=&quot;1 day&quot;
 | # 2014-11-23 19:21:08
 | t.shift type=&quot;strds&quot; input=&quot;precipitation_daily&quot;
 |     granularity=&quot;12 hours&quot;
 |
 +----------------------------------------------------------------------------+
t.rast.list input=precipitation_daily
name|mapset|start_time|end_time
prec_1|PERMANENT|2012-01-01 12:00:00|2012-01-02 12:00:00
prec_2|PERMANENT|2012-01-02 12:00:00|2012-01-03 12:00:00
prec_3|PERMANENT|2012-01-03 12:00:00|2012-01-04 12:00:00
prec_4|PERMANENT|2012-01-04 12:00:00|2012-01-05 12:00:00
prec_5|PERMANENT|2012-01-05 12:00:00|2012-01-06 12:00:00
prec_6|PERMANENT|2012-01-06 12:00:00|2012-01-07 12:00:00
</pre> <h2>SEE ALSO</h2>
<p><i></i> <i>t.create,</i> <i>t.register,</i> <i>t.snap</i> <i></i></p> <h2>AUTHOR</h2>
<p>Sören Gebbert, Thünen Institute of Climate-Smart Agriculture</p> <h2>SOURCE CODE</h2>
<p>Available at: t.shift source code (history)</p>
<p>Latest change: Thursday Dec 18 07:11:47 2025 in commit: cf870a5e49fd2643a55de543467edf5c2e61d640</p>
<p>Main index | Temporal index | Topics index | Keywords index | Graphical index | Full index</p>
<p>© 2003-2026 GRASS Development Team, GRASS 8.5.0 Reference Manual</p>
