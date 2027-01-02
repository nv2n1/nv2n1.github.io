---
title: "shp2pgsql(1)"
name: "shp2pgsql"
section: "1"
letter: "s"
url: "/docs/linux/man/1-shp2pgsql/"
description: "shp2pgsql – shapefile to postgis loader"
---

<p>shp2pgsql – shapefile to postgis loader</p>
 <h2>SYNTAX</h2>
<p>shp2pgsql [<i>options</i>] <i>shapefile</i> [<i>schema</i><b>.</b>]<i>table</i></p>
 <h2>DESCRIPTION</h2>
<p>The shp2pgsql data loader converts ESRI Shape files into SQL suitable for insertion into a PostGIS/PostgreSQL database.</p>
<p>Version: 1.1.5 (2006/10/06)</p>
 <h2>USAGE</h2>
<p>The &lt;shapefile&gt; is the name of the shape file, without any extension information. For example, 'roads' would be the name of the shapefile comprising the 'roads.shp', 'roads.shx', and 'roads.dbf' files.</p>
<p>The &lt;tablename&gt; is the (optionally schema-qualified) name of the database table you want the data stored in in the database. Within that table, the geometry will be placed in the 'geo_value' column by default.</p>
 <h2>OPTIONS</h2>
<p>The loader has several operating modes distinguished by command line flags:</p>
<p>(Note that -a, -c, -d and -p are mutually exclusive.)</p>
<dl> 
<dt><b>-d</b></dt> 
<dd>Drops the database table before creating a new table with the data in the Shape file.</dd> 
<dt><b>-a</b></dt> 
<dd>Appends data from the Shape file into the database table. Note that to use this option to load multiple files, the files must have the same attributes and same data types.</dd> 
<dt><b>-c</b></dt> 
<dd>Creates a new table and populates it from the Shape file. This is the default mode.</dd> 
<dt><b>-p</b></dt> 
<dd>Only produces the table creation SQL code, without adding any actual data. This can be used if you need to completely separate the table creation and data loading steps.</dd> 
<dt><b>-D</b></dt> 
<dd>Use the PostgreSQL &quot;dump&quot; format for the output data. This can be combined with -a, -c and -d. It is much faster to load than the default &quot;insert&quot; SQL format. Use this for very large data sets.</dd> 
<dt><b>-w</b></dt> 
<dd>Output WKT format, instead of WKB. Note that this can introduce coordinate drifts due to loss of precision.</dd> 
<dt><b>-e</b></dt> 
<dd>Execute each statement on its own, without using a transaction. This allows loading of the majority of good data when there are some bad geometries that generate errors. Note that this cannot be used with the -D flag as the &quot;dump&quot; format always uses a transaction.</dd> 
<dt><b>-s</b> [&lt;<i>FROM_SRID</i>&gt;:]&lt;<i>SRID</i>&gt;</dt> 
<dd>Creates and populates the geometry tables with the specified SRID. If FROM_SRID is given, the geometries will be reprojected. Reprojection cannot be used with -D.</dd> 
<dt><b>-G</b></dt> 
<dd>Use the geography type instead of geometry. Geography is used to store lat/lon data. At the moment the only spatial reference supported is 4326.</dd> 
<dt><b>-g</b> &lt;<i>geometry_column</i>&gt;</dt> 
<dd>Specify the name of the geometry column (mostly useful in append mode).</dd> 
<dt><b>-k</b></dt> 
<dd>Keep identifiers case (column, schema and attributes). Note that attributes in Shapefile are usually all UPPERCASE.</dd> 
<dt><b>-m</b> &lt;<i>filename</i>&gt;</dt> 
<dd>Specify a file containing a set of mappings of (long) column names to 10 character DBF column names. The content of the file is one or more lines of two names separated by white space and no trailing or leading space: <p>COLUMNNAME DBFFIELD1\n <br/> AVERYLONGCOLUMNNAME DBFFIELD2\n</p> <p>etc.</p> </dd> 
<dt><b>-i</b></dt> 
<dd>Coerce all integers to standard 32-bit integers, do not create 64-bit bigints, even if the DBF header signature appears to warrant it.</dd> 
<dt><b>-S</b></dt> 
<dd>Generate simple Geometries instead of MULTIgeometries. Shape files don't differ between LINESTRINGs and MULTILINESTRINGs, so shp2pgsql generates MULTILINESTRINGs by default. This switch will produce LINESTRINGs instead, but shp2pgsql will fail when it hits a real MULTILINESTRING. The same works for POLYGONs vs. MULTIPOLYGONs.</dd> 
<dt><b>-W</b> &lt;<i>encoding</i>&gt;</dt> 
<dd>Specify the character <i>encoding</i> of Shapefile's attributes. If this option is used the output will be encoded in UTF-8.</dd> 
<dt><b>-I</b></dt> 
<dd>Create a GiST index on the geometry column.</dd> 
<dt><b>-N</b> &lt;<i>policy</i>&gt;</dt> 
<dd>Specify NULL geometries handling policy (insert,skip,abort).</dd> 
<dt><b>-T</b> &lt;<i>tablespace</i>&gt;</dt> 
<dd>Specify the tablespace for the new table. Indexes will still use the default tablespace unless the -X parameter is also used. The PostgreSQL documentation has a good description on when to use custom tablespaces.</dd> 
<dt><b>-X</b> &lt;<i>tablespace</i>&gt;</dt> 
<dd>Specify the tablespace for the new table's indexes. This applies to the primary key index, and the GIST spatial index if -I is also used.</dd> 
<dt><b>-?</b></dt> 
<dd>Display version and usage information.  </dd>
</dl> <h2>INSTALLATION</h2>
<p>To compile the program from source, simply run &quot;make&quot; in the source directory. Then copy the binary in your shell search path (or wherever you like). This text is also available as a man page in the ../doc/man/ directory, ready for copying it into the manual search path on unixoid systems.</p>
 <h2>EXAMPLES</h2>
<p>An example session using the loader to create an input file and uploading it might look like this:</p>
<p># <b>shp2pgsql shaperoads roadstable roadsdb &gt; roads.sql</b> <br/> # <b>psql -d roadsdb -f roads.sql</b></p>
<p>A conversion and upload can be done all in one step using UNIX pipes:</p>
<p># <b>shp2pgsql shaperoads roadstable roadsdb | psql -d roadsdb</b></p>
 <h2>AUTHORS</h2>
<p>Originally written by Jeff Lounsbury &lt;jeffloun@refractions.net&gt;. Improved and maintained by Sandro Santilli &lt;strk@kbt.io&gt;. Includes small contributions and improvements by others.</p>
<p>This application uses functionality from shapelib 1.2.9 by Frank Warmerdam &lt;warmerda@gdal.velocet.ca&gt; to read from ESRI Shape files.</p>
 <h2>SEE ALSO</h2>
<p>pgsql2shp(1)</p>
<p>More information is available at http://postgis.net</p>
