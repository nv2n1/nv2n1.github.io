---
title: "v.external.out(1)"
name: "v-external-out"
section: "1"
letter: "v"
url: "/docs/linux/man/1-v-external-out/"
description: "v.external.out – Defines vector output format."
---

<p><i></i><b>v.external.out</b> - Defines vector output format.</p> <h2>KEYWORDS</h2>
<p>vector, export, output, external, OGR, PostGIS</p> <h2>SYNOPSIS</h2>
<p>v.external.out v.external.out --help v.external.out [-frpg] [output=string] [format=string] [options=string[,string,...]] [loadsettings=name] [savesettings=name] [--overwrite] [--help] [--verbose] [--quiet] [--ui]</p><h3>Flags:</h3><dl> 
<dt><b>-f</b></dt> 
<dd>List supported formats and exit</dd> 
<dt><b>-r</b></dt> 
<dd>Cease using OGR/PostGIS, revert to native output and exit</dd> 
<dt><b>-p</b></dt> 
<dd>Print current status</dd> 
<dt><b>-g</b></dt> 
<dd>Print current status in shell script style</dd> 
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
<dt><b>output</b>=<i>string</i></dt> 
<dd>Name of output directory or OGR or PostGIS data source <br/> Examples: <br/>         ESRI Shapefile: directory containing a shapefile <br/>         MapInfo File: directory containing a mapinfo file <br/>         PostGIS database: connection string, eg. ’PG:dbname=db user=grass’</dd> 
<dt><b>format</b>=<i>string</i></dt> 
<dd>Format for output vector data <br/> Options: <i>AmigoCloud, BAG, CSV, Carto, DGN, DXF, ESRI_Shapefile, Elasticsearch, FITS, FlatGeobuf, GML, GPKG, GPSBabel, GPX, GeoJSON, GeoJSONSeq, GeoRSS, JML, JSONFG, KML, MBTiles, MEM, MSSQLSpatial, MVT, MapInfo_File, MapML, MiraMonVector, MySQL, NGW, ODS, OGR_GMT, OpenFileGDB, PCIDSK, PDF, PDS4, PGDUMP, PMTiles, PostgreSQL, S57, SQLite, Selafin, VDV, VICAR, WAsP, XLSX, netCDF, PostgreSQL</i> <br/> Default: <i>ESRI_Shapefile</i></dd> 
<dt><b>options</b>=<i>string[,</i><i>string</i>,...]</dt> 
<dd>Creation options <br/> Examples: <br/>         ’SHPT=POINTZ’: create 3D point Shapefile data <br/>         ’GEOM_TYPE=geography’: use geography PostGIS data <br/>         ’SCHEMA=grass’: create new PostGIS tables in ’grass’ schema</dd> 
<dt><b>loadsettings</b>=<i>name</i></dt> 
<dd>Name of input file to read settings from</dd> 
<dt><b>savesettings</b>=<i>name</i></dt> 
<dd>Name for output file where to save current settings</dd>
</dl><h2>DESCRIPTION</h2>
<p><i>v.external.out</i> instructs GRASS to write vector maps in external data format (e.g. ESRI Shapefile, Mapinfo, and others) using OGR library. PostGIS data can be also written by built-in GRASS-PostGIS data provider.</p> <h2>NOTES</h2>
<p>Number of available output formats (v.external.out -f) depends on OGR installation. ’PostgreSQL’ format is presented also when GRASS comes with PostgreSQL support (check for ’--with-postgres’ in g.version -b output).</p>
<p>To store geometry and attribute data in PostGIS database (’PostgreSQL’ format) GRASS uses built-in <i>GRASS-PostGIS data</i> <i>provider</i>. PostGIS data can be written also by OGR library when GRASS_VECTOR_OGR environmental variable is defined or GRASS is not compiled with PostgreSQL support.</p>
<p>Creation <b>options</b> refer to the output format specified by <b>format</b> option. See the list of valid creation options at OGR formats specification page, example for ESRI Shapefile or PostgreSQL/PostGIS format (section &quot;Layer Creation Options&quot;). Options are comma-separated pairs (key=value), the options are case-insensitive, eg. options=&quot;SCHEMA=myschema,FID=cat&quot;.</p> <h3>PostgreSQL/PostGIS Creation Options</h3>
<p>Note that built-in <i>GRASS-PostGIS data provider</i> (<b>format=PostgreSQL</b>) supports different creation <b>options</b> compared to PostgreSQL/PostGIS driver from OGR library:</p> <ul> <li>SCHEMA=&lt;name&gt; - name of schema where to create feature tables. If schema doesn’t exists, it’s automatically created when writing PostGIS data.</li> <li>FID=&lt;column&gt; - name of column which will be used as primary key (feature id), default: fid</li> <li>GEOMETRY_NAME=&lt;column&gt; name of column which will be used for storing geometry data in feature table, default: geom</li> <li>SPATIAL_INDEX=YES|NO - enable/disable spatial index on geometry column, default: YES</li> <li>PRIMARY_KEY=YES|NO - enable/disable primary key on FID column, default: YES</li> <li>SRID=&lt;value&gt; - spatial reference identifier, default: not defined</li> <li>TOPOLOGY=YES|NO - enable/disable native PostGIS topology, default: NO</li>
</ul><p>Options relevant only to topological output (TOPOLOGY=YES):</p><ul> <li>TOPOSCHEMA_NAME=&lt;schema name&gt; - name of PostGIS Topology schema (relevant only for TOPOLOGY=YES), default: topo_&lt;input&gt;</li> <li>TOPOGEOM_NAME=&lt;column&gt; - name of column which will be used for storing topogeometry data in feature table, default: topo</li> <li>TOPO_TOLERANCE=&lt;value&gt; - tolerance for PostGIS Topology schema, see CreateTopology function for details, default: 0</li> <li>TOPO_GEO_ONLY=YES|NO - store in PostGIS Topology schema only data relevant to Topo-Geo data model, default: NO</li> <li>SIMPLE_FEATURE=YES|NO - build simple features geometry in GEOMETRY_NAME column from topogeometry data, default: NO</li>
</ul><p>Note that topological output requires <b>PostGIS version 2 or later</b>.</p><h2>EXAMPLES</h2> <h3>ESRI Shapefile</h3>
<p><i>v.external.out</i> can be used along with <i>v.external</i> to process external geodata in GRASS while writing out the results directly eg. in ESRI Shapefile format: <br/>
</p>
<pre># register Shapefile in GRASS mapset:
v.external input=/path/to/shapefiles layer=cities
# define output directory for GRASS calculation results:
v.external.out output=$HOME/gisoutput
# do something (here: spatial query), write output directly as Shapefile
v.select ainput=cities atype=point binput=forests btype=area operator=within output=fcities
</pre>
<p>Current settings can be printed using <b>-p</b> or <b>-g</b> flag. <br/>
</p>
<pre>v.external.out -p
output: /path/to/home/gisoutput
format: ESRI Shapefile
</pre> <h3>PostGIS (simple features)</h3>
<p>PostGIS data can be accessed directly using <i>GRASS-PostGIS data</i> <i>provider</i> (GRASS must be compiled with PostgreSQL support). <br/>
</p>
<pre># register PostGIS table in GRASS mapset:
v.external output=PG:dbname=gisdb layer=cities
# define output PostGIS database for GRASS calculation results stored as simple features:
v.external.out output=PG:dbname=gisdb format=PostgreSQL
# do some processing...
</pre>
<p><i>Note:</i> If the environment variable GRASS_VECTOR_OGR is defined, or GRASS is compiled without PostgreSQL support then GRASS will use PostgreSQL driver from OGR library for reading and writing PostGIS data.</p> <h3>PostGIS Topology</h3>
<pre># define output PostGIS database for GRASS calculation results stored as topological elements:
v.external.out output=PG:dbname=gisdb format=PostgreSQL options=topology=YES
# do some processing...
</pre>
<p><i>Note:</i> PostGIS topological access is supported only in built-in <i>GRASS-PostGIS data provider</i>.</p> <h3>GRASS native format</h3>
<p>To restore original settings, ie. use the GRASS native format, type: <br/>
</p>
<pre>v.external.out -r
</pre> <h3>Restore settings</h3>
<p>Current settings can be stored to file by specifying <b>output</b> option. <br/>
</p>
<pre># define output PostGIS database for GRASS calculation with
# results stored as topological elements:
v.external.out output=PG:dbname=gisdb format=PostgreSQL \
  options=topology=YES savesettings=gisdb_topo.txt
# ... and do some processing in PostGIS Topology
</pre>
<p>Back to native format: <br/>
</p>
<pre>v.external.out -r
# do some processing in native format
</pre>
<p>Restore previous settings from &quot;gisdb_topo.txt&quot; file by specifying <b>loadsettings</b> option. <br/>
</p>
<pre>v.external.out loadsettings=gisdb_topo.txt
# ... and do some processing in PostGIS Topology
</pre> <h2>REFERENCES</h2> <ul> <li>GRASS-OGR data provider</li> <li>OGR vector library C API documentation</li> <li>GRASS-PostGIS data provider</li> <li>libpq - C Library</li>
</ul> <h2>SEE ALSO</h2>
<p><i></i> <i>v.external,</i> <i>v.in.ogr,</i> <i>v.out.ogr,</i> <i>v.out.postgis</i> <i></i></p>
<p>See also GRASS user wiki page for more examples.</p> <h2>AUTHOR</h2>
<p>Martin Landa, Czech Technical University in Prague, Czech Republic (development supported by Fondazione Edmund Mach and Comune di Trento, Italy)</p> <h2>SOURCE CODE</h2>
<p>Available at: v.external.out source code (history)</p>
<p>Latest change: Monday Dec 08 14:05:20 2025 in commit: 5eb9d11009059ec22a089de51a2f9dc5e39e4601</p>
<p>Main index | Vector index | Topics index | Keywords index | Graphical index | Full index</p>
<p>© 2003-2026 GRASS Development Team, GRASS 8.5.0 Reference Manual</p>
