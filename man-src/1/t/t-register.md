---
title: "t.register(1)"
name: "t-register"
section: "1"
letter: "t"
url: "/docs/linux/man/1-t-register/"
description: "t.register – Assigns timestamps and registers raster, vector and raster3d maps in a space time dataset."
---

<p><i></i><b>t.register</b> - Assigns timestamps and registers raster, vector and raster3d maps in a space time dataset.</p> <h2>KEYWORDS</h2>
<p>temporal, map management, register, time</p> <h2>SYNOPSIS</h2>
<p>t.register t.register --help t.register [-i] [input=name] [maps=name[,name,...]] [type=name] [file=name] [start=string] [end=string] [unit=string] [increment=string] [separator=character] [--overwrite] [--help] [--verbose] [--quiet] [--ui]</p><h3>Flags:</h3><dl> 
<dt><b>-i</b></dt> 
<dd>Create an interval (start and end time) in case an increment and the start time are provided</dd> 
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
<dt><b>input</b>=<i>name</i></dt> 
<dd>Name of the input space time dataset</dd> 
<dt><b>maps</b>=<i>name[,</i><i>name</i>,...]</dt> 
<dd>Name of the input maps</dd> 
<dt><b>type</b>=<i>name</i></dt> 
<dd>Type of the input map <br/> Options: <i>raster, vector, raster_3d</i> <br/> Default: <i>raster</i></dd> 
<dt><b>file</b>=<i>name</i></dt> 
<dd>Input file with map names, one per line <br/> Additionally the start time and the end time can be specified per line</dd> 
<dt><b>start</b>=<i>string</i></dt> 
<dd>Valid start date and time of the first map <br/> Format for absolute time: &quot;yyyy-mm-dd HH:MM:SS +HHMM&quot;, relative time is of type integer.</dd> 
<dt><b>end</b>=<i>string</i></dt> 
<dd>Valid end date and time of all map <br/> Format for absolute time: &quot;yyyy-mm-dd HH:MM:SS +HHMM&quot;, relative time is of type integer.</dd> 
<dt><b>unit</b>=<i>string</i></dt> 
<dd>Time stamp unit <br/> Unit must be set in case of relative timestamps <br/> Options: <i>years, months, days, hours, minutes, seconds</i></dd> 
<dt><b>increment</b>=<i>string</i></dt> 
<dd>Time increment, works only in conjunction with start option <br/> Time increment between maps for creation of valid time intervals (format for absolute time: NNN seconds, minutes, hours, days, weeks, months, years; format for relative time is of type integer: 5)</dd> 
<dt><b>separator</b>=<i>character</i></dt> 
<dd>Field separator character of the input file <br/> Special characters: pipe, comma, space, tab, newline <br/> Default: <i>pipe</i></dd>
</dl><h2>DESCRIPTION</h2>
<p>The module <i>t.register</i> has double functionality: it either only assigns timestamps to raster, 3D raster and vector maps in the temporal database (if <i>input</i> option is not provided, see below) or additionally, it also registers them within input space time datasets (stds). The existing timestamp modules r.timestamp, r3.timestamp and v.timestamp do not register the maps in the temporal database of GRASS. However, timestamps that have been created with these modules can be read and used by <i>t.register</i>. This works only for maps that are not already registered in the temporal database.</p>
<p>If the <i>input</i> option is not used (i.e., no stds is provided), maps will be only registered in the temporal database with assigned timestamps. If, on the other hand, the <i>input</i> option is used and a stds is provided, maps will be first registered in the temporal database (if not registered before) and then, in the stds specified. If the user wants to register maps that are already registered in the temporal database in a different stds, there is no need to pass information regarding start and end time, <i>t.register</i> will read timestamps from the temporal database (i.e., in this case only passing map names will be enough).</p>
<p>Maps can be specified both with their fully qualified map name, meaning e.g. <i>map@mapset</i> and without the mapset name included. If the mapset name is not provided in the input, <i>t.register</i> will look for the given map on the current search path and assign the matching mapset. If the map is not found on the current search path the module will fail. Thus, registering maps with fully qualified map name is slightly faster.</p>
<p>The module <i>t.register</i> supports absolute and relative time. The absolute temporal type refers to a fixed date while the relative temporal type refers to data without fixed timestamps (e.g., sequential maps used to calculate multi-decadal averages).</p>
<p>Maps can be registered by command line argument (i.e., a list of comma separated map names) or using an input file. The start time, end time and a temporal increment can be provided through command line or in the input file. End time and increment are mutually exclusive. The user can register single maps or a list of maps at once. Maps can be registered in several space time datasets using the same timestamp. For the case of vector time series, the user can also register a single vector map connected to different layers representing time steps using the <b>map:layer</b> notation (See example below).</p>
<p>The <i>increment</i> option and the <b>-i</b> flag (to create time intervals) work only in conjunction with the <b>start</b> option. If an input file with timestamps (either start time or start time and end time) is used, then the <i>increment</i> option and the <b>-i</b> flag are not supported.</p>
<p>Start time and end time with absolute time must be provided using the format <b>yyyy-mm-dd HH:MM:SS +HHMM</b>. It is also supported to specify only the date <b>yyyy-mm-dd</b>. In case of relative time, the temporal unit (years, months, days, hours, minutes or seconds) must be provided. In this case, the relative start time, end time and increment are integers.</p> <h2>NOTES</h2>
<p>The timestamps of registered maps will be stored in the temporal database and in the metadata of the grass maps in the spatial database. This assures that timestamps can always be accessed with <i>(r|r3|v).timestamp</i> and the temporal modules. Timestamps should only be modified with <i>t.register</i> because the <i>(r|r3|v).timestamp</i> modules have no access to the temporal database.</p> <h2>INPUT FILE FORMAT</h2>
<p>There are several options to register maps by means of a file. The input file consists of a list of map names, optionally along with timestamps. Each map name (and timestamps if provided) should be stored in a new line in this file.</p>
<p>When only map names are provided, the <i>increment</i> option and the <b>-i</b> flag are supported. However, when along with map names any kind of timestamp is provided, as well, the <i>increment</i> option and the <b>-i</b> are no longer supported.</p>
<p>Specification of map names only (<i>increment</i> option and <b>-i</b> flag supported): <br/>
</p>
<pre>terra_lst_day20020113
terra_lst_day20020114
terra_lst_day20020115
terra_lst_day20020116
terra_lst_day20020117
</pre>
<p>Specification of map names and absolute start time (date) of the time instances (no support for <i>increment</i> option nor <b>-i</b> flag): <br/>
</p>
<pre>terra_lst_day20020113|2002-01-13
terra_lst_day20020114|2002-01-14
terra_lst_day20020115|2002-01-15
terra_lst_day20020116|2002-01-16
terra_lst_day20020117|2002-01-17
</pre>
<p>Specification of map names and absolute start time (datetime) of the time instances (no support for <i>increment</i> option nor <b>-i</b> flag): <br/>
</p>
<pre>terra_lst_day20020113|2002-01-13 10:30
terra_lst_day20020114|2002-01-14 10:30
terra_lst_day20020115|2002-01-15 10:30
terra_lst_day20020116|2002-01-16 10:30
terra_lst_day20020117|2002-01-17 10:30
</pre>
<p>Specification of map names and absolute time interval with start and end time (no support for <i>increment</i> option nor <b>-i</b> flag): <br/>
</p>
<pre>prec_1|2001-01-01|2001-04-01
prec_2|2001-04-01|2001-07-01
prec_3|2001-07-01|2001-10-01
prec_4|2001-10-01|2002-01-01
prec_5|2002-01-01|2002-04-01
prec_6|2002-04-01|2002-07-01
</pre>
<p>Same as above but with fully qualified map names (no support for <i>increment</i> option nor <b>-i</b> flag): <br/>
</p>
<pre>prec_1@PERMANENT|2001-01-01|2001-04-01
prec_2@PERMANENT|2001-04-01|2001-07-01
prec_3@PERMANENT|2001-07-01|2001-10-01
prec_4@PERMANENT|2001-10-01|2002-01-01
prec_5@PERMANENT|2002-01-01|2002-04-01
prec_6@PERMANENT|2002-04-01|2002-07-01
</pre> <h3>Support for semantic labels</h3>
<p>For more information about semantic labels and image collections see <i>i.band.library</i> module.</p>
<p>Specification of map names and absolute start time (datetime) of the time instances. The last column indicates related semantic label. <br/>
</p>
<pre>T33UYP_20190331T094039_B01|2019-03-31 09:40:39|S2_1
T33UYP_20190331T094039_B10|2019-03-31 09:40:39|S2_10
T33UYP_20190331T094039_B02|2019-03-31 09:40:39|S2_2
T33UYP_20190331T094039_B05|2019-03-31 09:40:39|S2_5
T33UYP_20190331T094039_B11|2019-03-31 09:40:39|S2_11
T33UYP_20190331T094039_B08|2019-03-31 09:40:39|S2_8
T33UYP_20190331T094039_B12|2019-03-31 09:40:39|S2_12
T33UYP_20190331T094039_B8A|2019-03-31 09:40:39|S2_8A
T33UYP_20190331T094039_B06|2019-03-31 09:40:39|S2_6
T33UYP_20190331T094039_B04|2019-03-31 09:40:39|S2_4
T33UYP_20190331T094039_B03|2019-03-31 09:40:39|S2_3
T33UYP_20190331T094039_B09|2019-03-31 09:40:39|S2_9
</pre><p>In this case <i>t.register</i> assigns to given raster maps a semantic label similarly as <i>r.semantic.label</i> does. Such registered raster maps is possible to filter by a semantic label.</p><p>Please note that raster maps with semantic labels assigned can be registered only in STRDS created in TGIS DB version 3 or higher. <i>Older versions of TGIS DB are not supported.</i> TGIS DB version can be checked <i>t.connect</i> module.</p> <h2>EXAMPLE</h2> <h3>North Carolina dataset</h3> <h3>Using a text file</h3>
<p>Register maps in an absolute space time dataset, creating a time interval <br/>
</p>
<pre># first:  prepare a text file with a list of input maps (see above)
# second: register maps
t.register -i type=raster input=precipitation_monthly \
    file=list_of_input_maps.txt start=&quot;2009-01-01&quot; \
    increment=&quot;1 months&quot;
</pre> <h3>Using <i>g.list</i> to generate the input</h3>
<p>Register maps in an absolute space time dataset, creating a time interval <br/>
</p>
<pre>t.register -i type=raster input=precipitation_monthly \
    maps=`g.list raster pattern=&quot;*precip*&quot; sep=comma` start=&quot;2009-01-01&quot; \
    increment=&quot;1 months&quot;
</pre> <h3>Register a vector map with layers representing time steps</h3>
<p>Assume a vector map of points that represent meteorological stations and it is connected to different layers depicting daily time steps. In this example, only the fifth layer of the vector map will be registered. <br/>
</p>
<pre># the layer is specified behind the colon
t.register type=vector input=meteo_stations_nc_daily \
    maps=meteo_stations_nc:5 start=&quot;2009-01-05&quot;
</pre> <h3>Synthetic maps</h3>
<p>In this example we create 6 raster maps that will be registered in a single space time raster dataset named precip_abs using a monthly temporal granularity. The <b>-i</b> flag generates time intervals of the provided <i>increment</i>. The generated timestamps will be inspected using <i>r.timestamp</i> and <i>t.rast.list</i>. We will register an additional map with a timestamp that was set with <i>r.timestamp</i>. <br/>
</p>
<pre>r.mapcalc expression=&quot;prec_1 = 100&quot;
r.mapcalc expression=&quot;prec_2 = 200&quot;
r.mapcalc expression=&quot;prec_3 = 300&quot;
r.mapcalc expression=&quot;prec_4 = 400&quot;
r.mapcalc expression=&quot;prec_5 = 500&quot;
r.mapcalc expression=&quot;prec_6 = 600&quot;
t.create type=strds temporaltype=absolute \
    output=precip_abs title=&quot;Example&quot; \
    descr=&quot;Example&quot;
t.register -i type=raster input=precip_abs \
    maps=prec_1,prec_2,prec_3,prec_4,prec_5,prec_6 \
    start=&quot;2001-01-01&quot; increment=&quot;1 months&quot;
r.timestamp prec_1
1 Jan 2001 00:00:00 / 1 Feb 2001 00:00:00
r.timestamp prec_2
1 Feb 2001 00:00:00 / 1 Mar 2001 00:00:00
t.rast.list input=precip_abs
name|mapset|start_time|end_time
prec_1|PERMANENT|2001-01-01 00:00:00|2001-02-01 00:00:00
prec_2|PERMANENT|2001-02-01 00:00:00|2001-03-01 00:00:00
prec_3|PERMANENT|2001-03-01 00:00:00|2001-04-01 00:00:00
prec_4|PERMANENT|2001-04-01 00:00:00|2001-05-01 00:00:00
prec_5|PERMANENT|2001-05-01 00:00:00|2001-06-01 00:00:00
prec_6|PERMANENT|2001-06-01 00:00:00|2001-07-01 00:00:00
r.mapcalc expression=&quot;prec_7 = 700&quot;
r.timestamp map=prec_7 date=&quot;1 jul 2001 / 1 aug 2001&quot;
t.register type=raster input=precip_abs maps=prec_7
t.rast.list input=precip_abs
name|mapset|start_time|end_time
prec_1|PERMANENT|2001-01-01 00:00:00|2001-02-01 00:00:00
prec_2|PERMANENT|2001-02-01 00:00:00|2001-03-01 00:00:00
prec_3|PERMANENT|2001-03-01 00:00:00|2001-04-01 00:00:00
prec_4|PERMANENT|2001-04-01 00:00:00|2001-05-01 00:00:00
prec_5|PERMANENT|2001-05-01 00:00:00|2001-06-01 00:00:00
prec_6|PERMANENT|2001-06-01 00:00:00|2001-07-01 00:00:00
prec_7|PERMANENT|2001-07-01 00:00:00|2001-08-01 00:00:00
</pre> <h3>Importing and registering ECA&amp;D climatic data</h3>
<p>The European Climate Assessment &amp; Dataset (ECA&amp;D) project offers the E-OBS dataset which is a daily gridded observational dataset for precipitation, temperature and sea level pressure in Europe based on ECA&amp;D information. Download and decompress mean temperature data from: here. <br/>
</p>
<pre># import E-OBS V12 into a lat-long project (alternatively, use r.external)
r.in.gdal -oe input=tg_0.25deg_reg_1950-1964_v12.0.nc \
  output=temperature_mean offset=0
r.in.gdal -oe input=tg_0.25deg_reg_1965-1979_v12.0.nc \
  output=temperature_mean offset=5479 --o
r.in.gdal -oe input=tg_0.25deg_reg_1980-1994_v12.0.nc \
  output=temperature_mean offset=10957 --o
r.in.gdal -oe input=tg_0.25deg_reg_1995-2015_v12.0.nc \
  output=temperature_mean offset=16436 --o
# create STRDS
t.create type=strds output=temperature_mean_1950_2015_daily \
  temporaltype=absolute semantictype=mean \
  title=&quot;European mean temperature 1950-2015&quot; \
  description=&quot;The European daily mean temperature from ECAD&quot;
# create text file with all temperature_mean rasters, one per line,
# a) using a shell script
for i in `seq 1 23922` ; do
    echo temperature_mean.$i &gt;&gt; map_list.txt
done
# b) using a Python script
file = open(&quot;map_list.txt&quot;, &quot;w&quot;)
for i in range(23922):
    file.write(&quot;temperature_mean.%i\n&quot; % (i + 1))
file.close()
# register daily maps using the file created above
t.register -i type=raster input=temperature_mean_1950_2015_daily \
              file=map_list.txt start=&quot;1950-01-01&quot; increment=&quot;1 days&quot;
</pre> <h2>SEE ALSO</h2>
<p><i></i> <i>r.timestamp,</i> <i>t.create,</i> <i>t.info</i> <i></i></p>
<p>Maps registration examples in Temporal data processing Wiki</p> <h2>AUTHOR</h2>
<p>Sören Gebbert, Thünen Institute of Climate-Smart Agriculture</p> <h2>SOURCE CODE</h2>
<p>Available at: t.register source code (history)</p>
<p>Latest change: Thursday Dec 18 07:11:47 2025 in commit: cf870a5e49fd2643a55de543467edf5c2e61d640</p>
<p>Main index | Temporal index | Topics index | Keywords index | Graphical index | Full index</p>
<p>© 2003-2026 GRASS Development Team, GRASS 8.5.0 Reference Manual</p>
