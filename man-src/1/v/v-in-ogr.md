---
title: "v.in.ogr(1)"
name: "v-in-ogr"
section: "1"
letter: "v"
url: "/docs/linux/man/1-v-in-ogr/"
description: "v.in.ogr – Imports vector data into a GRASS vector map using OGR library."
---

<p><i></i><b>v.in.ogr</b> - Imports vector data into a GRASS vector map using OGR library.</p> <h2>KEYWORDS</h2>
<p>vector, import, OGR, topology, geometry, snapping, create project</p> <h2>SYNOPSIS</h2>
<p>v.in.ogr v.in.ogr --help v.in.ogr [-flc2tojrewi] input=string [gdal_config=string] [gdal_doo=string] [layer=string[,string,...]] [output=name] [spatial=xmin,ymin,xmax,ymax[,xmin,ymin,xmax,ymax,...]] [where=sql_query] [min_area=float] [type=string[,string,...]] [snap=float] [project=name] [columns=name[,name,...]] [encoding=string] [key=string] [geometry=name] [--overwrite] [--help] [--verbose] [--quiet] [--ui]</p><h3>Flags:</h3><dl> 
<dt><b>-f</b></dt> 
<dd>List supported OGR formats and exit</dd> 
<dt><b>-l</b></dt> 
<dd>List available OGR layers in data source and exit</dd> 
<dt><b>-c</b></dt> 
<dd>Do not clean polygons (not recommended)</dd> 
<dt><b>-2</b></dt> 
<dd>Force 2D output even if input is 3D <br/> Useful if input is 3D but all z coordinates are identical</dd> 
<dt><b>-t</b></dt> 
<dd>Do not create attribute table</dd> 
<dt><b>-o</b></dt> 
<dd>Override projection check (use current project’s CRS) <br/> Assume that the dataset has the same coordinate reference system (CRS) as the current project</dd> 
<dt><b>-j</b></dt> 
<dd>Perform projection check only and exit</dd> 
<dt><b>-r</b></dt> 
<dd>Limit import to the current region</dd> 
<dt><b>-e</b></dt> 
<dd>Extend region extents based on new dataset <br/> Also updates the default region if in the PERMANENT mapset</dd> 
<dt><b>-w</b></dt> 
<dd>Change column names to lowercase characters</dd> 
<dt><b>-i</b></dt> 
<dd>Create the project specified by the &quot;project&quot; parameter and exit. Do not import the vector data.</dd> 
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
<dd>Name of OGR datasource to be imported <br/> Examples: <br/>         ESRI Shapefile: directory containing shapefiles <br/>         MapInfo File: directory containing mapinfo files</dd> 
<dt><b>gdal_config</b>=<i>string</i></dt> 
<dd>GDAL configuration options <br/> Comma-separated list of key=value pairs</dd> 
<dt><b>gdal_doo</b>=<i>string</i></dt> 
<dd>GDAL dataset open options <br/> Comma-separated list of key=value pairs</dd> 
<dt><b>layer</b>=<i>string[,</i><i>string</i>,...]</dt> 
<dd>OGR layer name. If not given, all available layers are imported <br/> Examples: <br/>         ESRI Shapefile: shapefile name <br/>         MapInfo File: mapinfo file name</dd> 
<dt><b>output</b>=<i>name</i></dt> 
<dd>Name for output vector map</dd> 
<dt><b>spatial</b>=<i>xmin,ymin,xmax,ymax[,</i><i>xmin,ymin,xmax,ymax</i>,...]</dt> 
<dd>Import subregion only <br/> Format: xmin,ymin,xmax,ymax - usually W,S,E,N</dd> 
<dt><b>where</b>=<i>sql_query</i></dt> 
<dd>WHERE conditions of SQL statement without ’where’ keyword <br/> Example: income &lt; 1000 and population &gt;= 10000</dd> 
<dt><b>min_area</b>=<i>float</i></dt> 
<dd>Minimum size of area to be imported (square meters) <br/> Smaller areas and islands are ignored. Should be greater than snap^2 <br/> Default: <i>0.0001</i></dd> 
<dt><b>type</b>=<i>string[,</i><i>string</i>,...]</dt> 
<dd>Optionally change default input type <br/> Options: <i>point, line, boundary, centroid</i> <br/> Default: <i></i> <br/> <b>point</b>: import area centroids as points <br/> <b>line</b>: import area boundaries as lines <br/> <b>boundary</b>: import lines as area boundaries <br/> <b>centroid</b>: import points as centroids</dd> 
<dt><b>snap</b>=<i>float</i></dt> 
<dd>Snapping threshold for boundaries (map units) <br/> ’-1’ for no snap <br/> Default: <i>-1</i></dd> 
<dt><b>project</b>=<i>name</i></dt> 
<dd>Name for new project (location) to create</dd> 
<dt><b>columns</b>=<i>name[,</i><i>name</i>,...]</dt> 
<dd>List of column names to be used instead of original names, first is used for category column</dd> 
<dt><b>encoding</b>=<i>string</i></dt> 
<dd>Encoding value for attribute data <br/> Overrides encoding interpretation, useful when importing ESRI Shapefile</dd> 
<dt><b>key</b>=<i>string</i></dt> 
<dd>Name of column used for categories <br/> If not given, categories are generated as unique values and stored in ’cat’ column</dd> 
<dt><b>geometry</b>=<i>name</i></dt> 
<dd>Name of geometry column <br/> If not given, all geometry columns from the input are used</dd>
</dl><h2>DESCRIPTION</h2>
<p><i>v.in.ogr</i> imports vector data from files and database connections supported by the OGR library) into the current project (previously called location) and mapset.</p>
<p>If the <b>layer</b> parameter is not given, all available OGR layers are imported as separate GRASS layers into one GRASS vector map. If several OGR layer names are given, all these layers are imported as separate GRASS layers into one GRASS vector map.</p>
<p>The optional <b>spatial</b> parameter defines spatial query extents. This parameter allows the user to restrict the region to a spatial subset while importing the data. All vector features completely or partially falling into this rectangle subregion are imported. The <b>-r</b> current region flag is identical, but uses the current region settings as the spatial bounds (see <i>g.region</i>).</p> <h3>Supported Vector Formats</h3>
<p><i>v.in.ogr</i> uses the OGR library which supports various vector data formats including ESRI Shapefile, Mapinfo File, UK .NTF, SDTS, TIGER, IHO S-57 (ENC), DGN, GML, GPX, AVCBin, REC, Memory, OGDI, and PostgreSQL, depending on the local OGR installation. For details see the OGR format overview. The <b>-f</b> prints a list of the vector formats supported by the system’s OGR (Simple Features Library). The OGR (Simple Features Library) is part of the GDAL library, hence GDAL needs to be installed to use <i>v.in.ogr</i>.</p>
<p>The list of actually supported formats can be printed by <b>-f</b> flag.</p> <h3>Topology cleaning</h3>
<p>Topology cleaning on areas is automatically performed, but may fail in special cases. In these cases, a <b>snap</b> threshold value is estimated from the imported vector data and printed out at the end. The vector data can then be imported again with the suggested <b>snap</b> threshold value which is incremented by powers of 10 until either an estimated upper limit for the threshold value is reached or the topology cleaning on areas was successful. In some cases, manual cleaning might be required or areas are truly overlapping, e.g. buffers created with non-topological software.</p>
<p>The <b>min_area</b> threshold value is being specified as area size in map units with the exception of latitude-longitude projects in which it is being specified solely in square meters.</p>
<p>The <b>snap</b> threshold value is used to snap boundary vertices to each other if the distance in map units between two vertices is not larger than the threshold. Snapping is by default disabled with -1. See also the <i>v.clean</i> manual.</p> <h3>Overlapping polygons</h3>
<p>When importing overlapping polygons, the overlapping parts will become new areas with multiple categories, one unique category for each original polygon. An original polygon will thus be converted to multiple areas with the same shared category. These multiple areas will therefore also link to the same entry in the attribute table. A single category value may thus refer to multiple non-overlapping areas which together represent the original polygon overlapping with another polygon. The original polygon can be recovered by using <i>v.extract</i> with the desired category value or <b>where</b> statement and the <b>-d</b> flag to dissolve common boundaries.</p> <h2>Project Creation</h2>
<p><i>v.in.ogr</i> attempts to preserve coordinate reference system (CRS) information when importing datasets if the source format includes such information, and if the OGR driver supports it. If the CRS of the source dataset does not match the CRS of the current project <i>v.in.ogr</i> will report an error message (&quot;Coordinate reference system of dataset does not appear to match current project&quot;).</p>
<p>If the user wishes to ignore the difference between the coordinate system of the source data and the current project, they may pass the <b>-o</b> flag to override the CRS check.</p>
<p>If the user wishes to import the data with the full CRS definition, it is possible to have <i>v.in.ogr</i> automatically create a new project based on the CRS and extents of the file being read. This is accomplished by passing the name to be used for the new project via the <b>project</b> parameter. Upon completion of the command, a new project will have been created (with only a PERMANENT mapset), and the vector map will have been imported with the indicated <b>output</b> name into the PERMANENT mapset.</p>
<p>An interesting wrapper command around <i>v.in.ogr</i> is v.import which reprojects (if needed) the vector dataset during import to the CRS of the current project.</p> <h2>NOTES</h2> <h3>Table column names: supported characters</h3>
<p>The characters which are eligible for table column names are limited by the SQL standard. Supported are: <br/>
</p>
<pre>[A-Za-z][A-Za-z0-9_]*
</pre>
<p>This means that SQL neither supports ’.’ (dots) nor ’-’ (minus) nor ’#’ in table column names. Also a table name must start with a character, not a number.</p>
<p><i>v.in.ogr</i> converts ’.’, ’-’ and ’#’ to ’_’ (underscore) during import. The <b>-w</b> flag changes capital column names to lowercase characters as a convenience for SQL usage (lowercase column names avoid the need to quote them if the attribute table is stored in a SQL DBMS such as PostgreSQL). The <b>columns</b> parameter is used to define new column names during import.</p>
<p>The DBF database specification limits column names to 10 characters. If the default DB is set to DBF and the input data contains longer column/field names, they will be truncated. If this results in multiple columns with the same name then <i>v.in.ogr</i> will produce an error. In this case you will either have to modify the input data or use <i>v.in.ogr</i>’s <b>columns</b> parameter to rename columns to something unique. (hint: copy and modify the list given with the error message). Alternatively, change the local DB with <i>db.connect</i>.</p> <h3>File encoding</h3>
<p>When importing ESRI Shapefiles the OGR library tries to read the LDID/codepage setting from the .dbf file and use it to translate string fields to UTF-8. LDID &quot;87 / 0x57&quot; is treated as ISO8859_1 which may not be appropriate for many languages. Unfortunately it is not clear what other values may be appropriate (see example below). To change encoding the user can set up SHAPE_ENCODING environmental variable or simply to define encoding value using <b>encoding</b> parameter.</p>
<p>Value for <b>encoding</b> also affects text recoding when importing DXF files. For other formats has encoding value no effect.</p> <h3>Defining the key column</h3>
<p>Option <b>key</b> specifies the column name used for feature categories. This column must be integer. If not specified, categories numbers are generated starting with 1 and stored in the column named &quot;cat&quot;.</p> <h3>Supports of multiple geometry columns</h3>
<p>Starting with GDAL 1.11 the library supports multiple geometry columns in OGR. By default <i>v.in.ogr</i> reads all geometry columns from given layer. The user can choose desired geometry column by <b>geometry</b> option, see example below.</p> <h3>Latitude-longitude data: Vector postprocessing after import</h3>
<p>For vector data like a grid, horizontal lines need to be broken at their intersections with vertical lines (<b>v.clean ... tool=break</b>).</p> <h2>EXAMPLES</h2>
<p>The command imports various vector formats:</p> <h3>SHAPE files</h3>
<pre>v.in.ogr input=/home/user/shape_data/test_shape.shp output=grass_map
</pre>
<p>Alternate method: <br/>
</p>
<pre>v.in.ogr input=/home/user/shape_data layer=test_shape output=grass_map
</pre>
<p>Define encoding value for attribute data (in this example we expect attribute data in Windows-1250 encoding; ie. in Central/Eastern European languages that use Latin script, Microsoft Windows encoding). <br/>
</p>
<pre>v.in.ogr input=/home/user/shape_data/test_shape.shp output=grass_map encoding=cp1250
</pre> <h3>MapInfo files</h3>
<pre>v.in.ogr input=./ layer=mapinfo_test output=grass_map
</pre> <h3>Arc Coverage</h3>
<p>We import the Arcs and Label points, the module takes care to build areas. <br/>
</p>
<pre>v.in.ogr input=gemeinden layer=LAB,ARC type=centroid,boundary output=mymap
</pre> <h3>E00 file</h3>
<p>See also <i>v.in.e00</i>.</p>
<p>First we have to convert the E00 file to an Arc Coverage with ’avcimport’ (AVCE00 tools, use <i>e00conv</i> first in case that <i>avcimport</i> fails): <br/>
</p>
<pre>avcimport e00file coverage
v.in.ogr input=coverage layer=LAB,ARC type=centroid,boundary output=mymap
</pre> <h3>SDTS files</h3>
<p>You have to select the CATD file. <br/>
</p>
<pre>v.in.ogr input=CITXCATD.DDF output=cities
</pre> <h3>TIGER files</h3>
<pre>v.in.ogr input=input/2000/56015/ layer=CompleteChain,PIP output=t56015_all \
type=boundary,centroid snap=-1
</pre> <h3>PostGIS tables</h3>
<p>Import polygons as areas: <br/>
</p>
<pre>v.in.ogr input=&quot;PG:host=localhost dbname=postgis user=postgres&quot; layer=polymap \
output=polygons type=boundary,centroid
</pre>
<p>If the table containing the polygons are in a specific schema, you can use: <br/>
</p>
<pre>v.in.ogr input=&quot;PG:host=localhost dbname=postgis user=postgres&quot; \
layer=myschema.polymap \
output=polygons type=boundary,centroid
</pre>
<p>Generally, <i>v.in.ogr</i> just follows the format-specific syntax defined by the OGR library.</p> <h3>OpenStreetMap (OSM)</h3>
<p>OSM data are available in .osm (XML based) and .pbf (optimized binary) formats. The .pbf format is recommended because file sizes are smaller. The OSM driver will categorize features into 5 layers :</p> <ul> <li><b>points</b>: &quot;node&quot; features that have significant tags attached.</li> <li><b>lines</b>: &quot;way&quot; features that are recognized as non-area.</li> <li><b>multilinestrings</b>: &quot;relation&quot; features that form a multilinestring(type = ’multilinestring’ or type = ’route’).</li> <li><b>multipolygons</b>: &quot;relation&quot; features that form a multipolygon (type = ’multipolygon’ or type = ’boundary’), and &quot;way&quot; features that are recognized as area.</li> <li><b>other_relations</b>: &quot;relation&quot; features that do not belong to any of the above layers.</li>
</ul><p>It is recommended to import one layer at a time, and to select features with the <b>where</b> option, e.g. to import roads, use
</p><pre>v.in.ogr where=&quot;highway &gt;&lt; ’’&quot;
</pre>
<p>i.e. the OSM tag <i>highway</i> must be set.</p>
<p>When importing administrative boundaries from OSM, it is important to not only select administrative boundaries, but also the admin level to be imported (valid range is 1 - 11), e.g. with <br/>
</p>
<pre>v.in.ogr where=&quot;boundary = ’administrative’ and admin_level = ’1’&quot;
</pre>
<p>The OSM topological model differs from the GRASS topological model. OSM topologically correct connections of lines can be on all vertices of a line. During import, lines are automatically split at those vertices where an OSM connection to another line exists.</p>
<p>Import of OSM data requires a configuration file, defined with the OSM_CONFIG_FILE configuration option. In the data folder of the GDAL distribution, you can find a osmconf.ini file that can be customized to fit your needs. See OSM map features for keys and their values. You should set &quot;other_tags=no&quot; to avoid problems with import or querying the imported vector. Once a OSM_CONFIG_FILE has been created, OSM data can be imported with e.g. <br/>
</p>
<pre>export OSM_CONFIG_FILE=/path/to/osmconf.ini
v.in.ogr input=name.pbf layer=lines output=osm_data
</pre> <h3>Oracle Spatial</h3>
<p>Note that you have to set the environment-variables ORACLE_BASE, ORACLE_SID, ORACLE_HOME and TNS_ADMIN accordingly. <br/>
</p>
<pre>v.in.ogr input=OCI:username/password@database_instance output=grasslayer layer=roads_oci
</pre> <h3>Multiple geometry columns</h3>
<p>This example shows how to work with data which contain multiple geometry per feature. The number of geometry columns per feature can be checked by <i>v.external</i> together with <b>-t</b> flag. <br/>
</p>
<pre>v.external -t input=20141130_ST_UKSH.xml.gz
...
Okresy,point,1,DefinicniBod
Okresy,multipolygon,1,OriginalniHranice
Okresy,multipolygon,1,GeneralizovaneHranice
...
</pre>
<p>In our example layer &quot;Okresy&quot; has three geometry columns: &quot;DefinicniBod&quot;, &quot;OriginalniHranice&quot; and &quot;GeneralizovanaHranice&quot;. By default <i>v.in.ogr</i> reads data from all three geometry columns. The user can specify desired geometry column by <b>geometry</b> option, in this case the module will read geometry only from the specified geometry column. In the example below, the output vector map will contain only geometry saved in &quot;OriginalniHranice&quot; geometry column. <br/>
</p>
<pre>v.in.ogr input=20141130_ST_UKSH.xml.gz layer=Okresy geometry=OriginalniHranice
</pre> <h2>WARNINGS</h2>
<p>If a message like <br/>
</p>
<pre>WARNING: Area size 1.3e-06, area not imported
</pre>
<p>appears, the <b>min_area</b> may be adjusted to a smaller value so that all areas are imported. Otherwise tiny areas are filtered out during import (useful to polish digitization errors or non-topological data).</p>
<p>If a message like <br/>
</p>
<pre>Try to import again, snapping with at least 1e-008: ’snap=1e-008’
</pre><p>appears, then the map to be imported contains topological errors. The message suggests a value for the <i>snap</i> parameter to be tried. For more details, see above in <i>Topology Cleaning</i>.</p><h2>ERROR MESSAGES</h2> <h3>SQL syntax errors</h3>
<p>Depending on the currently selected SQL driver, error messages such as follows may arise: <br/>
</p>
<pre>DBMI-SQLite driver error:
Error in sqlite3_prepare():
near &quot;ORDER&quot;: syntax error
</pre>
<p>Or: <br/>
</p>
<pre>DBMI-DBF driver error:
SQL parser error:
syntax error, unexpected DESC, expecting NAME processing ’DESC
</pre>
<p>This indicates that a column name in the input dataset corresponds to a reserved SQL word (here: ’ORDER’ and ’DESC’ respectively). A different column name has to be used in this case. The <b>columns</b> parameter can be used to assign different column names on the fly in order to avoid using reserved SQL words. For a list of SQL reserved words for SQLite (the default driver), see here.</p> <h3>Projection errors</h3>
<pre>Coordinate reference system of dataset does not appear to match the current project.
</pre>
<p>Here you need to create or use a project whose CRS matches that of the vector data you wish to import. Try using <b>project</b> parameter to create a new project based upon the CRS information in the file. If desired, you can then reproject it to another project with <i>v.proj</i>.</p> <h2>REFERENCES</h2> <ul> <li>OGR vector library</li> <li>OGR vector library C API documentation</li>
</ul> <h2>SEE ALSO</h2>
<p><i></i> <i>db.connect,</i> <i>v.clean,</i> <i>v.extract,</i> <i>v.build.polylines,</i> <i>v.edit,</i> <i>v.external,</i> <i>v.import,</i> <i>v.in.db,</i> <i>v.in.e00,</i> <i>v.out.ogr</i> <i></i></p>
<p>GRASS Wiki page: Import of Global datasets</p> <h2>AUTHORS</h2>
<p>Original author: Radim Blazek, ITC-irst, Trento, Italy <br/> Location and spatial extent support by Markus Neteler and Paul Kelly <br/> Various improvements by Markus Metz <br/> Multiple geometry columns support by Martin Landa, OSGeoREL, Czech Technical University in Prague, Czech Republic</p> <h2>SOURCE CODE</h2>
<p>Available at: v.in.ogr source code (history)</p>
<p>Latest change: Friday Jan 02 21:25:59 2026 in commit: 83362df5af36c1e7d95fad93dff0a57b4dfde476</p>
<p>Main index | Vector index | Topics index | Keywords index | Graphical index | Full index</p>
<p>© 2003-2026 GRASS Development Team, GRASS 8.5.0 Reference Manual</p>
