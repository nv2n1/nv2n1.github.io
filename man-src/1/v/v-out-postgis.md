---
title: "v.out.postgis(1)"
name: "v-out-postgis"
section: "1"
letter: "v"
url: "/docs/linux/man/1-v-out-postgis/"
description: "v.out.postgis – Exports a vector map layer to PostGIS feature table."
---

<p><i></i><b>v.out.postgis</b> - Exports a vector map layer to PostGIS feature table.</p> <h2>KEYWORDS</h2>
<p>vector, export, output, PostGIS, simple features, topology, 3D</p> <h2>SYNOPSIS</h2>
<p>v.out.postgis v.out.postgis --help v.out.postgis [-tl2] input=name [type=string[,string,...]] [layer=string] output=string [output_layer=name] [output_link=name] [options=key=value[,key=value,...]] [--overwrite] [--help] [--verbose] [--quiet] [--ui]</p><h3>Flags:</h3><dl> 
<dt><b>-t</b></dt> 
<dd>Do not export attribute table</dd> 
<dt><b>-l</b></dt> 
<dd>Export PostGIS topology instead of simple features</dd> 
<dt><b>-2</b></dt> 
<dd>Force 2D output even if input is 3D <br/> Useful if input is 3D but all z coordinates are identical</dd> 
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
<dd>Name of input vector map</dd> 
<dt><b>type</b>=<i>string[,</i><i>string</i>,...]</dt> 
<dd>Input feature type <br/> Options: <i>point, line, boundary, centroid, area, face, kernel, auto</i> <br/> Default: <i>auto</i></dd> 
<dt><b>layer</b>=<i>string</i></dt> 
<dd>Layer number or name <br/> Default: <i>1</i></dd> 
<dt><b>output</b>=<i>string</i> <b>[required]</b></dt> 
<dd>Name for output PostGIS datasource <br/> Starts with ’PG’ prefix, eg. ’PG:dbname=grass’</dd> 
<dt><b>output_layer</b>=<i>name</i></dt> 
<dd>Name for output PostGIS layer <br/> If not specified, input name is used</dd> 
<dt><b>output_link</b>=<i>name</i></dt> 
<dd>Name for output vector map defined as a link to the PostGIS feature table <br/> If not specified, the vector link is not created. The link can be also manually created by ’v.external’ module.</dd> 
<dt><b>options</b>=<i>key=value[,</i><i>key=value</i>,...]</dt> 
<dd>Creation options <br/> Examples: <br/>         ’FID=cat’: define feature id column ’cat’ <br/>         ’GEOMETRY_NAME=wkb_geometry’: define geometry column ’wkb_geometry’ <br/>         ’SPATIAL_INDEX=NO’: do not create spatial index on geometry column</dd>
</dl><h2>DESCRIPTION</h2>
<p><i>v.out.postgis</i> exports an existing GRASS vector map layer to PostGIS feature table. Features without category are skipped.</p>
<p>By default GRASS topological features are converted into simple features (see OGC Simple Feature Access specification for details). Flag <b>-l</b> allows to export vector features as topological elements stored in PostGIS Topology schema. Note that topological export requires PostGIS version 2 or later.</p>
<p>Additional creation options can be defined by <b>options</b> parameter:</p> <ul> <li>FID=&lt;column&gt; - name of column which will be used as primary key (feature id), default: fid</li> <li>GEOMETRY_NAME=&lt;column&gt; name of column which will be used for storing geometry data in feature table, default: geom</li> <li>SPATIAL_INDEX=YES|NO - enable/disable creating spatial index on geometry column, default: YES</li> <li>PRIMARY_KEY=YES|NO - enable/disable adding primary key on FID column, default: YES</li> <li>SRID=&lt;value&gt; - spatial reference identifier, default: not defined</li>
</ul><p>PostGIS Topology related options (relevant only for <b>-l</b> flag):</p><ul> <li>TOPOSCHEMA_NAME=&lt;schema name&gt; - name of PostGIS Topology schema, default: topo_&lt;input&gt;</li> <li>TOPOGEOM_NAME=&lt;column&gt; - name of column which will be used for storing topogeometry data in feature table, default: topo</li> <li>TOPO_TOLERANCE=&lt;value&gt; - tolerance for PostGIS Topology schema, see CreateTopology function for details, default: 0</li> <li>TOPO_GEO_ONLY=YES|NO - store in PostGIS Topology schema only data relevant to Topo-Geo data model, default: NO</li>
</ul> <p>Creation <b>options</b> are comma-separated pairs (key=value), the options are case-insensitive. Note that <b>options</b> defined by <i>v.external.out</i> are ignored by <i>v.out.postgis</i>.</p>
<p><i>v.out.postgis</i> optionally also creates a new vector map in the current mapset if <b>output_link</b> is defined.</p> <h2>NOTES</h2>
<p>By default <i>v.out.postgis</i> exports vector data as <i>simple</i> <i>features</i>, ie. boundaries and centroids (forming topological areas) become polygons, isles become holes. Geometry of simple feature elements is stored in PostGIS feature table in the column named &quot;geom&quot;. Name of the geometry column can be changed by <b>options=</b>GEOMETRY_NAME=&lt;column&gt;. Note that for exporting vector features as simple features can be alternatively used PostgreSQL driver from OGR library through <i>v.out.ogr</i> module.</p>
<p>Also note that it’s allowed to store in the feature table only features of the same type, ie. mixing of points and lines is not currently possible. The feature type is determined for output feature table from the first vector feature accessing data sequentially (<b>type=auto</b>). Vector features of other types are during export skipped. User can choose preferable feature type by <b>type</b> parameter. Only single type is currently allowed (see TODO section for details).</p>
<p><i>v.out.postgis</i> currently supports only three basic output simple feature types: Points, Linestrings and Polygons. Also 3D features of the same type are supported, eg. 3D points are exported as PointZ simple feature. Faces are exported as 3D polygons. 3D features are written to the output automatically if input vector map is 3D. If <b>-2</b> flag is given then the output is always 2D (z-coordinate is silently ignored for 3D input vector maps).</p>
<p>Multigeometries are not currently supported. Features with the same category are exported as multiple single features.</p>
<p><i>v.out.postgis</i> also allows exporting vector features as <i>topological elements</i> in PostGIS Topology schema. PostGIS Topology extension uses three tables to store basic topological elements which forms topological objects like areas or isles in GRASS terminology. <i>Nodes</i> (0-dimensional topological elements) are stored in &quot;node&quot; table, <i>edges</i> (1-dimensional elements) in &quot;edge&quot; table and <i>faces</i> (2-dimensional elements) in &quot;face&quot; table.</p> <ul> <li>GRASS nodes are stored in <i>node</i> table</li> <li>GRASS points are stored in <i>node</i> table as regular nodes</li> <li>GRASS centroids are stored in <i>node</i> table as regular nodes (&quot;containing_face&quot; refers to related area)</li> <li>GRASS lines are stored in <i>edge</i> table</li> <li>GRASS boundaries are stored in <i>edge</i> table</li> <li>GRASS areas are stored in <i>face</i> table</li>
</ul><p>Tables <i>node</i>, <i>edge</i> and <i>face</i> are stored in given topological schema. By default <i>v.out.postgis</i> defines its name as topo_&lt;input&gt;. Alternatively, the name for topology schema can be defined by <b>options=</b>TOPOSCHEMA_NAME=&lt;name&gt;.</p><h2>EXAMPLES</h2> <h3>Export Simple Features</h3>
<p>Export vector map &quot;urbanarea&quot; as feature table &quot;urbanarea&quot; located in database &quot;grass&quot;, schema &quot;public&quot;. Note that this database schema is automatically used when not defined by the user. <br/>
</p>
<pre>v.out.postgis input=urbanarea output=&quot;PG:dbname=grass&quot;
</pre>
<p>GRASS areas are converted into polygons, isles into holes. We can check the number or created polygons by simple SQL query below. <br/>
</p>
<pre>db.select driver=pg database=grass \
 sql=&quot;SELECT ST_GeometryType(geom) as geom_type, count(*) from urbanarea group by geom_type&quot;
geom_type|count
ST_Polygon|657
</pre>
<p><i>Note:</i> same procedure can be done by <i>v.out.ogr</i> module, eg. <br/>
</p>
<pre>v.out.ogr input=urbanarea output=&quot;PG:dbname=grass&quot; format=PostgreSQL
</pre>
<p>In this case GRASS vector data are exported to PostGIS database using OGR library, namely using PostgreSQL driver. Contrary to the <i>v.out.ogr</i> module, <i>v.out.postgis</i> is using directly PostGIS data provider which is part of GRASS vector engine. Besides that, <i>v.out.postgis</i> is optimized for PostGIS export including topological access to the data.</p> <h3>Export data into specific database schema</h3>
<p>Database schema for storing exported data can be defined by <b>output_layer</b> as &lt;schema_name&gt;.&lt;table_name&gt;. If the specified schema doesn’t exist in the database, then it’s automatically created.</p>
<p>Export vector map &quot;bridges&quot; as feature table in database schema &quot;grassout&quot;. <br/>
</p>
<pre>v.out.postgis input=bridges output=&quot;PG:dbname=grass&quot; output_layer=grassout.bridges
</pre> <h3>Export data with creation options</h3>
<p>Example below demonstrates how to define name for geometry column and disable building spatial index. Spatial reference system is defined by srid identifier which corresponds in this case with EPSG 3358 (North Carolina dataset). <br/>
</p>
<pre>v.out.postgis input=roadsmajor output=&quot;PG:dbname=grass&quot; options=&quot;GEOMETRY_NAME=wkb_geometry,SPATIAL_INDEX=NO,SRID=3358&quot;
</pre> <h3>Link exported data</h3>
<p>Exported data can be linked as vector map created in the current mapset by specifying <b>output_link</b> parameter. In the example below vector map &quot;busstopsall&quot; from PERMANENT mapset is exported into &quot;grass&quot; PostGIS database. <i>v.out.postgis</i> after successful export also creates in the current mapset GRASS vector map as a link to the PostGIS feature table. <br/>
</p>
<pre>v.out.postgis input=busstopsall@PERMANENT output=&quot;PG:dbname=grass&quot; output_link=busstopsall_pg
</pre>
<p>Created link can be checked by <i>v.info</i>: <br/>
</p>
<pre> v.info busstopsall_pg
...
 |----------------------------------------------------------------------------|
 | Map format:      PostGIS (PostgreSQL)                                      |
 | DB table:        public.busstopsall                                        |
 | DB name:         grass                                                     |
 | Geometry column: geom                                                      |
 | Feature type:    point                                                     |
 | Topology:        pseudo (simple features)                                  |
 |----------------------------------------------------------------------------|
...
</pre> <h3>Export data without attributes</h3>
<p><i>v.out.postgis</i> allows ignoring attributes when exporting vector features by specifying <b>-t</b> flag. Command below exports vector features without attributes. The feature will contain only two columns, the fid and geometry column. <br/>
</p>
<pre>v.out.postgis -t input=railroads output=&quot;PG:dbname=grass&quot;
</pre> <h3>Export topological data</h3>
<p>By default <i>v.out.postgis</i> exports data as simple features. Flag <b>-l</b> allows exporting data as topological elements instead of simple features. Export topological elements is stored in PostGIS Topology schema. <br/>
</p>
<pre>v.out.postgis -l input=busroutesall output=&quot;PG:dbname=grass&quot;
</pre>
<p>For more info about PostGIS Topology implementation in GRASS see the wiki page.</p> <h2>TODO</h2> <ul> <li>Multi-feature export</li> <li>Allow mixed features (points, lines)</li> <li>Support other simple feature types like GeometryCollection and others</li> <li>Implement missing options from <i>v.out.ogr</i>: <b>-a</b>, <b>-s</b>, <b>-c</b>, <b>-p</b>, <b>-n</b></li> <li>Add options: <b>cats</b>, <b>where</b></li>
</ul> <h2>REQUIREMENTS</h2> <dl> 
<dt>•</dt> 
<dd>PostGIS 2.x or later for topological export (flag <b>-l</b>)</dd>
</dl> <h2>REFERENCES</h2> <ul> <li>OGC Simple Feature Access specification</li> <li>PostGIS Topology documentation</li> <li>GRASS-PostGIS data provider</li>
</ul> <h2>SEE ALSO</h2>
<p><i></i> <i>v.out.ogr,</i> <i>v.external,</i> <i>v.external.out,</i> <i>v.in.ogr</i> <i></i></p>
<p>See also PostGIS and PostGIS Topology wiki page from GRASS User Wiki.</p> <h2>AUTHOR</h2>
<p>Martin Landa, Czech Technical University in Prague, Czech Republic (development supported by Fondazione Edmund Mach and Comune di Trento, Italy)</p> <h2>SOURCE CODE</h2>
<p>Available at: v.out.postgis source code (history)</p>
<p>Latest change: Friday Aug 08 09:39:19 2025 in commit: ed72c71d8580e872cd6fd345c84a15c324764465</p>
<p>Main index | Vector index | Topics index | Keywords index | Graphical index | Full index</p>
<p>© 2003-2026 GRASS Development Team, GRASS 8.5.0 Reference Manual</p>
