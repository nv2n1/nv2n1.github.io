---
title: "v.in.db(1)"
name: "v-in-db"
section: "1"
letter: "v"
url: "/docs/linux/man/1-v-in-db/"
description: "v.in.db – Creates new vector (points) map from database table containing coordinates."
---

<p><i></i><b>v.in.db</b> - Creates new vector (points) map from database table containing coordinates.</p> <h2>KEYWORDS</h2>
<p>vector, import, database, points</p> <h2>SYNOPSIS</h2>
<p>v.in.db v.in.db --help v.in.db [-t] table=name [driver=name] [database=name] x=name y=name [z=name] [key=name] [where=sql_query] output=name [--overwrite] [--help] [--verbose] [--quiet] [--ui]</p><h3>Flags:</h3><dl> 
<dt><b>-t</b></dt> 
<dd>Use imported table as attribute table for new map</dd> 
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
<dt><b>table</b>=<i>name</i> <b>[required]</b></dt> 
<dd>Input table name</dd> 
<dt><b>driver</b>=<i>name</i></dt> 
<dd>Name of database driver <br/> Options: <i>dbf, mysql, odbc, ogr, pg, sqlite</i> <br/> Default: <i>sqlite</i></dd> 
<dt><b>database</b>=<i>name</i></dt> 
<dd>Name of database <br/> Default: <i>$GISDBASE/$LOCATION_NAME/$MAPSET/sqlite/sqlite.db</i></dd> 
<dt><b>x</b>=<i>name</i> <b>[required]</b></dt> 
<dd>Name of column containing x coordinate</dd> 
<dt><b>y</b>=<i>name</i> <b>[required]</b></dt> 
<dd>Name of column containing y coordinate</dd> 
<dt><b>z</b>=<i>name</i></dt> 
<dd>Name of column containing z coordinate</dd> 
<dt><b>key</b>=<i>name</i></dt> 
<dd>Name of column containing category number <br/> Must refer to an integer column</dd> 
<dt><b>where</b>=<i>sql_query</i></dt> 
<dd>WHERE conditions of SQL statement without ’where’ keyword <br/> Example: income &lt; 1000 and population &gt;= 10000</dd> 
<dt><b>output</b>=<i>name</i> <b>[required]</b></dt> 
<dd>Name for output vector map</dd>
</dl><h2>DESCRIPTION</h2>
<p><i>v.in.db</i> creates a new vector point map from database table or file containing coordinates.</p> <h2>NOTES</h2>
<p>If GRASS comes with OGR support than <i>v.in.db</i> allows importing data from different input files, eg. CSV or MS Excel (assuming that GDAL/OGR library is compiled with this support).</p>
<p><i>v.in.db</i> creates key column &quot;cat&quot; automatically when <b>key</b> option is not given. Note that this operation is possible to perform only when <b>-t</b> flag is not given. Currently, automated creation of key column is supported only when default DB driver for output vector map is SQLite driver otherwise <b>key</b> option must be specified by the user. Default DB driver is defined by <i>db.connect</i>.</p> <h2>EXAMPLES</h2> <h3>Creating a map from PostgreSQL table</h3>
<pre>v.in.db driver=pg database=&quot;host=myserver.itc.it,dbname=mydb&quot; \
        table=pat_stazioni x=east y=north z=quota key=id output=pat_stazioni
</pre>
<p>If an ID column is not present in the PostgreSQL table, a new column should be added. See PostgreSQL DB driver page for details.</p> <h3>Creating a map from PostGIS</h3>
<p>To extract coordinate values from PostGIS, functions have to be used: <br/>
</p>
<pre>v.in.db driver=pg database=&quot;host=myserver.itc.it,dbname=mydb&quot; \
        table=station x=&quot;x(geom)&quot; y=&quot;y(geom)&quot; z=&quot;z(geom)&quot; key=id out=meteostations
</pre>
<p>If an ID column is not present in the PostgreSQL table, a new column should be added. See PostgreSQL DB driver page for details.</p>
<p>Alternatively a vector point map can be imported from PostGIS database using <i>v.in.ogr</i>.</p> <h3>Creating a map from Open Document spreadsheet (ODS) file</h3>
<p>A new vector point map is created from given sheet in ODS file. The <b>database</b> option points to the ODS file. Option <b>table</b> is the name of selected spreadsheet list, the <b>key</b> option is the identifier column: <br/>
</p>
<pre># preview table structure with OGR tool (table name is &quot;Layer name&quot; here):
ogrinfo -al -so meteodata.ods
# import sheet from ODS into map
v.in.db key=ID table=mysheet x=long y=lat z=height output=meteodata \
         driver=ogr database=meteodata.ods
</pre> <h3>Creating a map from MS Excel file</h3>
<p>A new vector point map is created from given sheet in MS Excel file. The <b>database</b> option points to the file in MS Excel format. Option <b>table</b> is name of the selected spreadsheet &quot;List1&quot;: <br/>
</p>
<pre>v.in.db table=List1 x=long y=lat z=height output=meteodata \
         driver=ogr database=meteodata.xls
</pre>
<p>Note that in this example the <b>key</b> option is omitted. In this case <i>v.in.db</i> tries to add key column automatically. This requires SQLite to be a default DB driver.</p> <h3>Creating a map from DBF table</h3>
<p>A new 3D point vector map is created from DBF table. Column ’idcol’ contains unique row IDs. The <b>database</b> option is the directory where the DBF file is stored. <br/>
</p>
<pre>v.in.db driver=dbf database=/home/user/tables/ table=pointsfile x=x y=y z=z \
        key=idcol out=dtmpoints
</pre>
<p>To check result: <br/>
</p>
<pre>v.info dtmpoints
v.info -c dtmpoints
</pre>
<p>If DB driver for output vector map is different from SQLite driver and an ID column is missing in the DBF file, it has to be added beforehand, e.g. with OpenOffice. Alternatively, import the table with <i>db.in.ogr</i> into GRASS and then with <i>v.in.db</i> from the imported table (<i>db.in.ogr</i> optionally adds an unique ID column).</p> <h3>Creating a point map from DBF table for selected records only</h3>
<p>The user can import only selected vector points from a table using the <b>where</b> parameter (see above for general DBF handling): <br/>
</p>
<pre>v.in.db driver=dbf  database=/home/user/tables/ table=pointsfile x=x y=y z=z \
        key=idcol out=dtmpoints where=&quot;x NOT NULL and z &gt; 100&quot;
</pre> <h3>Creating a map from SQLite table</h3>
<p>A new vector point map is created from table in SQLite database file. Column ’idcol’ contains unique row IDs. The <b>database</b> option is the SQLite database file. <br/>
</p>
<pre>v.in.db driver=sqlite database=/home/user/tables/mysqlite.db table=pointsfile x=x y=y z=z \
        key=idcol out=dtmpoints
</pre> <h2>SEE ALSO</h2>
<p><i></i> <i>db.execute,</i> <i>db.in.ogr,</i> <i>v.info,</i> <i>v.in.geonames,</i> <i>v.in.ogr,</i> <i>v.to.db</i> <i></i></p>
<p>SQL support in GRASS</p> <h2>AUTHORS</h2>
<p>Radim Blazek <br/> Various updates for GRASS 7 by Martin Landa, Czech Technical University in Prague, Czech Republic</p> <h2>SOURCE CODE</h2>
<p>Available at: v.in.db source code (history)</p>
<p>Latest change: Friday Sep 05 13:38:35 2025 in commit: ba8bacf1885bf46c06623094659497cf6adf3fcb</p>
<p>Main index | Vector index | Topics index | Keywords index | Graphical index | Full index</p>
<p>© 2003-2026 GRASS Development Team, GRASS 8.5.0 Reference Manual</p>
