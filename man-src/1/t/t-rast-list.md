---
title: "t.rast.list(1)"
name: "t-rast-list"
section: "1"
letter: "t"
url: "/docs/linux/man/1-t-rast-list/"
description: "t.rast.list – Lists registered maps of a space time raster dataset."
---

<p><i></i><b>t.rast.list</b> - Lists registered maps of a space time raster dataset.</p> <h2>KEYWORDS</h2>
<p>temporal, map management, raster, list, time</p> <h2>SYNOPSIS</h2>
<p>t.rast.list t.rast.list --help t.rast.list [-u] input=name [order=string[,string,...]] [columns=string[,string,...]] [where=sql_query] [method=string] [granule=string] format=name [separator=character] [output=name] [--overwrite] [--help] [--verbose] [--quiet] [--ui]</p><h3>Flags:</h3><dl> 
<dt><b>-u</b></dt> 
<dd>Suppress printing of column names</dd> 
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
<dt><b>order</b>=<i>string[,</i><i>string</i>,...]</dt> 
<dd>Sort the space time dataset by category <br/> Options: <i>id, name, semantic_label, creator, mapset, temporal_type, creation_time, start_time, end_time, north, south, west, east, nsres, ewres, cols, rows, number_of_cells, min, max</i></dd> 
<dt><b>columns</b>=<i>string[,</i><i>string</i>,...]</dt> 
<dd>Columns to be printed to stdout <br/> Options: <i>id, name, semantic_label, creator, mapset, temporal_type, creation_time, start_time, end_time, north, south, west, east, nsres, ewres, cols, rows, number_of_cells, min, max, interval_length, distance_from_begin</i></dd> 
<dt><b>where</b>=<i>sql_query</i></dt> 
<dd>WHERE conditions of SQL statement without ’where’ keyword used in the temporal GIS framework <br/> Example: start_time &gt; ’2001-01-01 12:30:00’</dd> 
<dt><b>method</b>=<i>string</i></dt> 
<dd>Method used for data listing <br/> Options: <i>list, cols, comma, delta, deltagaps, gran</i> <br/> Default: <i>list</i></dd> 
<dt><b>granule</b>=<i>string</i></dt> 
<dd>The granule to be used for listing. The granule must be specified as string eg.: absolute time &quot;1 months&quot; or relative time &quot;1&quot;</dd> 
<dt><b>format</b>=<i>name</i> <b>[required]</b></dt> 
<dd>Output format <br/> Options: <i>plain, line, json, yaml, csv</i> <br/> Default: <i>plain</i> <br/> <b>plain</b>: Plain text output <br/> <b>line</b>: Comma separated list of map names <br/> <b>json</b>: JSON (JavaScript Object Notation) <br/> <b>yaml</b>: YAML (YAML Ain’t Markup Language) <br/> <b>csv</b>: CSV (Comma Separated Values)</dd> 
<dt><b>separator</b>=<i>character</i></dt> 
<dd>Field separator character between the output columns <br/> Special characters: pipe, comma, space, tab, newline <br/> Default: <i>pipe</i></dd> 
<dt><b>output</b>=<i>name</i></dt> 
<dd>Name for output file</dd>
</dl><h2>DESCRIPTION</h2>
<p>List time stamped raster map layers that are registered in a space time raster dataset. <i>t.rast.list</i> provides several options to list map layers and their metadata. Listing of map layer can be ordered by metadata, metadata columns can be specified and SQL where conditions can be provided to select a map layer subset of the input space time raster dataset. Most of the raster map specific metadata is available for column selection, sorting and SQL where statements. Using the <b>method</b> option allows the specification of different methods to list map layers. Method <i>list</i> is the default option and sensitive to the <b>column</b>,<b>order</b> and <b>where</b> options.</p>
<p>To print interval length in days and distance from the begin use method <i>delta</i>. Method <i>deltagap</i> will additionally print temporal gaps between map layer. The <i>gran</i> method allows the listing of map layer sampled by a user defined <b>granule</b>. As default the granularity of the space time raster dataset is used for sampling.</p>
<p>While method <i>list</i> supports all columns except for interval_length and distance_from_begin, methods <i>delta</i>, <i>deltagap</i>, and <i>gran</i> support only the following columns: id, name, mapset, start_time, end_time, interval_length, and distance_from_begin. The option <b>order</b> is only available with method <i>list</i>.</p>
<p>Methods <i>cols</i> and <i>comma</i> are depreciated. The <i>cols</i> method is replaced by the <i>plain</i> format and the <i>comma</i> method is replaced by the <i>line</i> format.</p>
<p>The <b>format</b> option specifies the format of the output data. The default <i>plain</i> format will simply print user specified metadata columns of one map layer per line separated by a pipe by default. The <i>line</i> format will list fully qualified map names (name and mapset) as a comma-separated list of values that can be used as input for spatial modules. The <i>csv</i> format will print data in the CSV format using comma as the value separator (delimiter) and double quote for text field quoting. The <i>json</i> format generates JSON and, if the PyYAML package is installed, The <i>yaml</i> format generates YAML. The column (or item) separator can be specified with the <b>separator</b> option for <i>plain</i>, <i>line</i>, and <i>csv</i>.</p> <h2>EXAMPLES</h2>
<p>This example shows several options that are available for map layers listing.</p> <h3>Default query</h3>
<p>The following command is the default one, returning standard information like name, mapset, start_time, end_time of each map in the space time dataset</p>

<pre>t.rast.list tempmean_monthly
name|mapset|start_time|end_time
2009_01_tempmean|climate_2000_2012|2009-01-01 00:00:00|2009-02-01 00:00:00
2009_02_tempmean|climate_2000_2012|2009-02-01 00:00:00|2009-03-01 00:00:00
....
2012_11_tempmean|climate_2000_2012|2012-11-01 00:00:00|2012-12-01 00:00:00
2012_12_tempmean|climate_2000_2012|2012-12-01 00:00:00|2013-01-01 00:00:00
</pre> <h3>Add more info</h3>
<p>The following command let the user to choose the columns to show</p>

<pre>t.rast.list tempmean_monthly columns=name,start_time,min,max
name|start_time|min|max
2009_01_tempmean|2009-01-01 00:00:00|-3.380823|7.426054
2009_02_tempmean|2009-02-01 00:00:00|-1.820261|8.006386
...
2009_01_tempmean|2009-01-01 00:00:00|-3.380823|7.426054
2009_02_tempmean|2009-02-01 00:00:00|-1.820261|8.006386
</pre> <h3>Filtering the result by value</h3>
<p>In this example the result is filtered showing only the maps with max value major than 24</p>

<pre>t.rast.list tempmean_monthly columns=name,start_time,min,max where=&quot;max &gt; 24&quot;
name|start_time|min|max
2009_06_tempmean|2009-06-01 00:00:00|15.962669|25.819681
2009_07_tempmean|2009-07-01 00:00:00|15.32852|26.103664
2009_08_tempmean|2009-08-01 00:00:00|16.37995|27.293282
....
2012_06_tempmean|2012-06-01 00:00:00|14.929379|24.000651
2012_07_tempmean|2012-07-01 00:00:00|18.455802|28.794653
2012_08_tempmean|2012-08-01 00:00:00|15.718526|26.151115
</pre> <h3>Filtering the result by time range</h3>
<p>In this example the result is filtered showing only the maps which fall into a specified time range (from .. to):</p>

<pre>t.rast.list tempmean_monthly columns=name,start_time,min,max \
  where=&quot;start_time &gt; ’2009-06-01 00:00:00’ and start_time &lt; ’2012-08-01 00:00:00’&quot;
name|start_time|min|max
2009_06_tempmean|2009-06-01 00:00:00|15.962669|25.819681
2009_07_tempmean|2009-07-01 00:00:00|15.32852|26.103664
2009_08_tempmean|2009-08-01 00:00:00|16.37995|27.293282
....
2012_06_tempmean|2012-06-01 00:00:00|14.929379|24.000651
2012_07_tempmean|2012-07-01 00:00:00|18.455802|28.794653
2012_08_tempmean|2012-08-01 00:00:00|15.718526|26.151115
</pre> <h3>Filtering the result by selecting recurring timestamps</h3>
<p>In this example the result is filtered showing only the maps which fall into a specified recurring time range (here one month per year): <br/>
</p>
<pre>t.rast.list Tseasonal_fieldata_garda where=&quot;strftime(’%m’, start_time)=’06’&quot;
</pre> <h3>Using method option</h3>
<p>Method option is able to show raster in different way. By default <i>cols</i> value is used, the value <i>comma</i> will print only the list of maps inside the space time dataset:</p>

<pre>t.rast.list method=comma input=tempmean_monthly
2009_01_tempmean@climate_2009_2012,2009_02_tempmean@climate_2009_2012,2009_03_tempmean@climate_2009_2012, \
2009_04_tempmean@climate_2009_2012,2009_05_tempmean@climate_2009_2012,2009_06_tempmean@climate_2009_2012, \
2009_07_tempmean@climate_2009_2012,2009_08_tempmean@climate_2009_2012,2009_09_tempmean@climate_2009_2012, \
2009_10_tempmean@climate_2009_2012,2009_11_tempmean@climate_2009_2012,2009_12_tempmean@climate_2009_2012, \
2010_01_tempmean@climate_2009_2012,2010_02_tempmean@climate_2009_2012,2010_03_tempmean@climate_2009_2012, \
2010_04_tempmean@climate_2009_2012,2010_05_tempmean@climate_2009_2012,2010_06_tempmean@climate_2009_2012, \
2010_07_tempmean@climate_2009_2012,2010_08_tempmean@climate_2009_2012,2010_09_tempmean@climate_2009_2012, \
2010_10_tempmean@climate_2009_2012,2010_11_tempmean@climate_2009_2012,2010_12_tempmean@climate_2009_2012, \
2011_01_tempmean@climate_2009_2012,2011_02_tempmean@climate_2009_2012,2011_03_tempmean@climate_2009_2012, \
2011_04_tempmean@climate_2009_2012,2011_05_tempmean@climate_2009_2012,2011_06_tempmean@climate_2009_2012, \
2011_07_tempmean@climate_2009_2012,2011_08_tempmean@climate_2009_2012,2011_09_tempmean@climate_2009_2012, \
2011_10_tempmean@climate_2009_2012,2011_11_tempmean@climate_2009_2012,2011_12_tempmean@climate_2009_2012, \
2012_01_tempmean@climate_2009_2012,2012_02_tempmean@climate_2009_2012,2012_03_tempmean@climate_2009_2012, \
2012_04_tempmean@climate_2009_2012,2012_05_tempmean@climate_2009_2012,2012_06_tempmean@climate_2009_2012, \
2012_07_tempmean@climate_2009_2012,2012_08_tempmean@climate_2009_2012,2012_09_tempmean@climate_2009_2012, \
2012_10_tempmean@climate_2009_2012,2012_11_tempmean@climate_2009_2012,2012_12_tempmean@climate_2009_2012
</pre><p>The <i>delta</i> value calculate the interval between maps and the distance from the first map:</p>
<pre>t.rast.list method=delta input=tempmean_monthly
id|name|mapset|start_time|end_time|interval_length|distance_from_begin
2009_01_tempmean@climate_2000_2012|2009_01_tempmean|climate_2000_2012|2009-01-01 00:00:00|2009-02-01 00:00:00|31.0|0.0
2009_02_tempmean@climate_2000_2012|2009_02_tempmean|climate_2000_2012|2009-02-01 00:00:00|2009-03-01 00:00:00|28.0|31.0
2009_03_tempmean@climate_2000_2012|2009_03_tempmean|climate_2000_2012|2009-03-01 00:00:00|2009-04-01 00:00:00|31.0|59.0
...
2012_10_tempmean@climate_2000_2012|2012_10_tempmean|climate_2000_2012|2012-10-01 00:00:00|2012-11-01 00:00:00|31.0|1369.0
2012_11_tempmean@climate_2000_2012|2012_11_tempmean|climate_2000_2012|2012-11-01 00:00:00|2012-12-01 00:00:00|30.0|1400.0
2012_12_tempmean@climate_2000_2012|2012_12_tempmean|climate_2000_2012|2012-12-01 00:00:00|2013-01-01 00:00:00|31.0|1430.0
</pre><p>The <i>gran</i> value it is used to return data sampled by a user defined granule. As default the granularity of the space time raster dataset is used for sampling.</p>
<pre>t.rast.list  method=gran input=tempmean_monthly
id|name|mapset|start_time|end_time|interval_length|distance_from_begin
2009_01_tempmean@climate_2009_2012|2009_01_tempmean|climate_2009_2012|2009-01-01 00:00:00|2009-02-01 00:00:00|31.0|0.0
2009_02_tempmean@climate_2009_2012|2009_02_tempmean|climate_2009_2012|2009-02-01 00:00:00|2009-03-01 00:00:00|28.0|31.0
2009_03_tempmean@climate_2009_2012|2009_03_tempmean|climate_2009_2012|2009-03-01 00:00:00|2009-04-01 00:00:00|31.0|59.0
2009_04_tempmean@climate_2009_2012|2009_04_tempmean|climate_2009_2012|2009-04-01 00:00:00|2009-05-01 00:00:00|30.0|90.0
....
2012_09_tempmean@climate_2009_2012|2012_09_tempmean|climate_2009_2012|2012-09-01 00:00:00|2012-10-01 00:00:00|30.0|1339.0
2012_10_tempmean@climate_2009_2012|2012_10_tempmean|climate_2009_2012|2012-10-01 00:00:00|2012-11-01 00:00:00|31.0|1369.0
2012_11_tempmean@climate_2009_2012|2012_11_tempmean|climate_2009_2012|2012-11-01 00:00:00|2012-12-01 00:00:00|30.0|1400.0
2012_12_tempmean@climate_2009_2012|2012_12_tempmean|climate_2009_2012|2012-12-01 00:00:00|2013-01-01 00:00:00|31.0|1430.0
</pre>

<pre>t.rast.list  method=gran input=tempmean_monthly gran=&quot;2 months&quot;
id|name|mapset|start_time|end_time|interval_length|distance_from_begin
2009_01_tempmean@climate_2009_2012|2009_01_tempmean|climate_2009_2012|2009-01-01 00:00:00|2009-03-01 00:00:00|59.0|0.0
2009_03_tempmean@climate_2009_2012|2009_03_tempmean|climate_2009_2012|2009-03-01 00:00:00|2009-05-01 00:00:00|61.0|59.0
2009_05_tempmean@climate_2009_2012|2009_05_tempmean|climate_2009_2012|2009-05-01 00:00:00|2009-07-01 00:00:00|61.0|120.0
....
2012_07_tempmean@climate_2009_2012|2012_07_tempmean|climate_2009_2012|2012-07-01 00:00:00|2012-09-01 00:00:00|62.0|1277.0
2012_09_tempmean@climate_2009_2012|2012_09_tempmean|climate_2009_2012|2012-09-01 00:00:00|2012-11-01 00:00:00|61.0|1339.0
2012_11_tempmean@climate_2009_2012|2012_11_tempmean|climate_2009_2012|2012-11-01 00:00:00|2013-01-01 00:00:00|61.0|1400.0
</pre><p>For the <i>deltagaps</i> value you can see the example for space time vector dataset t.vect.list</p><h3>Reading raster names in Python</h3>
<pre>result = json.loads(
    gs.read_command(
        &quot;t.rast.list&quot;, input=&quot;tempmean_monthly&quot;, format=&quot;json&quot;
    )
)
for item in result[&quot;data&quot;]:
    print(item[&quot;name&quot;])
</pre> <h3>Filtering the result by semantic label</h3>
<p>Semantic label can be assigned to raster maps by <i>r.semantic.label</i> module or even when registering raster maps into STRDS by <i>t.register</i>.</p>
<p>Name of STRDS can be extended by semantic label used for filtering. Name of STRDS and semantic label is split by a <i>single</i> <i>dot</i>. <br/>
</p>
<pre>t.rast.list input=test.S2_1
</pre><p>Note that semantic label filtering is <i>supported by all temporal</i> <i>modules</i>.</p><p>Also note that only STRDS can be filtered by semantic label, see <i>r.semantic.label</i> for current limitations.</p> <h2>SEE ALSO</h2>
<p><i></i> <i>g.list,</i> <i>t.create,</i> <i>t.info,</i> <i>t.list,</i> <i>t.rast3d.list,</i> <i>t.vect.list</i> <i></i></p>
<p>Temporal data processing Wiki</p> <h2>AUTHOR</h2>
<p>Sören Gebbert, Thünen Institute of Climate-Smart Agriculture</p> <h2>SOURCE CODE</h2>
<p>Available at: t.rast.list source code (history)</p>
<p>Latest change: Saturday Feb 14 00:16:26 2026 in commit: ae1ae67e52b94c5cef185fac50aa33b38a56875f</p>
<p>Main index | Temporal index | Topics index | Keywords index | Graphical index | Full index</p>
<p>© 2003-2026 GRASS Development Team, GRASS 8.5.0 Reference Manual</p>
