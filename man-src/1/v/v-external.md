---
title: "v.external(1)"
name: "v-external"
section: "1"
letter: "v"
url: "/docs/linux/man/1-v-external/"
description: "v.external – Creates a new pseudo-vector map as a link to an OGR-supported layer or a PostGIS feature table."
---

<p><i></i><b>v.external</b> - Creates a new pseudo-vector map as a link to an OGR-supported layer or a PostGIS feature table.</p> <h2>KEYWORDS</h2>
<p>vector, import, external, OGR, PostGIS, level1</p> <h2>SYNOPSIS</h2>
<p>v.external v.external --help v.external [-ojfltb] input=string [layer=name] [where=sql_query] [output=name] [--overwrite] [--help] [--verbose] [--quiet] [--ui]</p><h3>Flags:</h3><dl> 
<dt><b>-o</b></dt> 
<dd>Override projection check (use current project’s CRS) <br/> Assume that the dataset has the same coordinate reference system as the current project</dd> 
<dt><b>-j</b></dt> 
<dd>Perform projection check only and exit</dd> 
<dt><b>-f</b></dt> 
<dd>List supported formats and exit</dd> 
<dt><b>-l</b></dt> 
<dd>List available layers in data source and exit</dd> 
<dt><b>-t</b></dt> 
<dd>List available layers including feature type in data source and exit <br/> Format: layer name,type,projection check,geometry</dd> 
<dt><b>-b</b></dt> 
<dd>Do not build topology <br/> Advantageous when handling a large number of points</dd> 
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
<dt><b>input</b>=<i>string</i> <b>[required]</b></dt> 
<dd>Name of input OGR or PostGIS data source <br/> Examples: <br/>         ESRI Shapefile: directory containing a shapefile <br/>         MapInfo File: directory containing a mapinfo file <br/>         PostGIS database: connection string, eg. ’PG:dbname=db user=grass’</dd> 
<dt><b>layer</b>=<i>name</i></dt> 
<dd>Name of OGR layer or PostGIS feature table to be linked <br/> Examples: <br/>         ESRI Shapefile: shapefile name <br/>         MapInfo File: mapinfo file name <br/>         PostGIS database: table name</dd> 
<dt><b>where</b>=<i>sql_query</i></dt> 
<dd>WHERE conditions of SQL statement without ’where’ keyword <br/> Example: income &lt; 1000 and population &gt;= 10000</dd> 
<dt><b>output</b>=<i>name</i></dt> 
<dd>Name for output GRASS vector map (default: input layer)</dd>
</dl><h2>DESCRIPTION</h2>
<p><i>v.external</i> creates new vector map as a link to external OGR layer or PostGIS feature table. OGR (Simple Features Library) is part of the GDAL library, so you need to install GDAL to use <i>v.external</i> for external OGR layers. Note that a PostGIS feature table can be linked also using built-in <i>GRASS-PostGIS</i> <i>data driver</i> (requires GRASS to be built with PostgreSQL support).</p> <h2>NOTES</h2>
<p>The simple feature data model used by OGR (or PostGIS) is very different from the topological format used by GRASS. Instead of true topology, so called ’pseudo topology’ is created for data linked by <i>v.external</i>. User should learn the difference between those two formats, because <b>some modules</b> working correctly with GRASS native data, <b>can produce wrong results</b> with input vector maps created by <i>v.external</i>.</p>
<p><b>Limitations:</b></p>
<p>Due to these data model differences <i>v.external</i> does not work with all data formats. In general, for all formats that do not have a key column (e.g. SHAPE file), attributes are not accessible, and attributes would get lost when modifying the geometries. Therefore it is generally not safe to link vector data with <i>v.external</i>. In many cases it does not make sense to use <i>v.external</i> linked data with simple features, instead vector data should be imported with <i>v.import</i> or <i>v.in.ogr</i> to get true topology support. Importantly, point cloud data which do not have topology, can be linked with <i>v.external</i> as long as there are no attributes attached to these point cloud data, or if the format of the point cloud data has a key column that allows linking vector geometries to attributes.</p>
<p>See <i>v.db.connect</i> for an example of maintaining attributes in external DBMS in also writable mode.</p> <h3>Supported OGR vector formats</h3>
<p>To list supported OGR formats, type <br/>
</p>
<pre>v.external -f
</pre>
<p>For details see GDAL web site.</p> <h2>EXAMPLES</h2> <h3>ESRI Shapefile</h3>
<p>Assuming that ’test_shape.shp’ is located in directory ’/home/user/shape_data’. <br/>
</p>
<pre>v.external input=/home/user/shape_data layer=test_shape output=grass_map
</pre> <h3>PostGIS layers</h3>
<p>By default, PostGIS links are created by built-in PostGIS support, ie. using <i>GRASS-PostGIS data driver</i>. If the environment variable GRASS_VECTOR_OGR exists, or GRASS is compiled without PostgreSQL support then GRASS will use OGR-PostgreSQL driver for creating a link.</p>
<p>List of layers for given data source can be printed by <b>-l</b> flag. <br/>
</p>
<pre>v.external input=&quot;PG:host=localhost user=postgres dbname=postgis&quot; -l
...
polymap
...
</pre><pre>v.external input=&quot;PG:host=localhost user=postgres dbname=postgis&quot; layer=polymap
</pre><p>Note: Authentication details (user password) can be preferably defined by <i>db.login</i>.</p><h3>MapInfo files</h3>
<p>Assuming that ’mapinfo_test’ MapInfo file is located in the current directory (&quot;.&quot;). <br/>
</p>
<pre>v.external input=./ layer=mapinfo_test output=grass_map
</pre> <h3>SDTS files</h3>
<p>Note: you have to select the CATD file <br/>
</p>
<pre>v.external input=CITXCATD.DDF output=cities
</pre> <h3>TIGER files</h3>
<pre>v.external input=input/2000/56015/ layer=CompleteChain,PIP output=t56015_all
</pre> <h3>Linking subset of features</h3>
<p>By <b>where</b> option only subset of features can be linked. In the example below only one feature (in this case a vector tile) will be linked as a new GRASS vector map. <br/>
</p>
<pre>v.external in=&quot;PG:dbname=tiles&quot; layer=wrs2_descending where=&quot;pr=191026&quot;
...
Number of areas: 1
...
</pre> <h2>REFERENCES</h2>
<p>OGR vector library C API documentation</p> <h2>SEE ALSO</h2>
<p><i></i> <i>v.external.out,</i> <i>v.clean,</i> <i>v.db.connect,</i> <i>v.import,</i> <i>v.in.db,</i> <i>v.in.ogr,</i> <i>v.out.ogr</i> <i></i></p>
<p>GDAL Library <br/> PostGIS</p>
<p>See also GRASS user wiki page for more examples.</p> <h2>AUTHORS</h2>
<p>Radim Blazek, ITC-Irst, Trento, Italy <br/> PostGIS support by Martin Landa, GeoForAll (OSGeoREL) Lab, Czech Technical University in Prague, Czech Republic</p> <h2>SOURCE CODE</h2>
<p>Available at: v.external source code (history)</p>
<p>Latest change: Monday Dec 08 21:47:55 2025 in commit: d3c6479bef77a58e3b5d85259303dbfb9c1babe8</p>
<p>Main index | Vector index | Topics index | Keywords index | Graphical index | Full index</p>
<p>© 2003-2026 GRASS Development Team, GRASS 8.5.0 Reference Manual</p>
