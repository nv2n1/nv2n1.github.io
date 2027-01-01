---
title: "db.copy(1)"
name: "db-copy"
section: "1"
letter: "d"
url: "/docs/linux/man/1-db-copy/"
description: "db.copy – Copy a table. Either ’from_table’ (optionally with ’where’) can be used or ’select’ option, but not ’from_table’ and ’select’ at the same time."
---

<p><i></i><b>db.copy</b> - Copy a table. <br/> Either ’from_table’ (optionally with ’where’) can be used or ’select’ option, but not ’from_table’ and ’select’ at the same time.</p> <h2>KEYWORDS</h2>
<p>database, attribute table, SQL</p> <h2>SYNOPSIS</h2>
<p>db.copy db.copy --help db.copy [from_driver=name] [from_database=name] [from_table=name] [to_driver=name] [to_database=name] to_table=name [where=sql_query] [select=string] [--overwrite] [--help] [--verbose] [--quiet] [--ui]</p><h3>Flags:</h3><dl> 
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
<dt><b>from_driver</b>=<i>name</i></dt> 
<dd>Input driver name <br/> Options: <i>dbf, mysql, odbc, ogr, pg, sqlite</i> <br/> Default: <i>sqlite</i></dd> 
<dt><b>from_database</b>=<i>name</i></dt> 
<dd>Input database name <br/> Default: <i>$GISDBASE/$LOCATION_NAME/$MAPSET/sqlite/sqlite.db</i></dd> 
<dt><b>from_table</b>=<i>name</i></dt> 
<dd>Input table name (only, if ’select’ is not used)</dd> 
<dt><b>to_driver</b>=<i>name</i></dt> 
<dd>Output driver name <br/> Options: <i>dbf, mysql, odbc, ogr, pg, sqlite</i> <br/> Default: <i>sqlite</i></dd> 
<dt><b>to_database</b>=<i>name</i></dt> 
<dd>Output database name <br/> Default: <i>$GISDBASE/$LOCATION_NAME/$MAPSET/sqlite/sqlite.db</i></dd> 
<dt><b>to_table</b>=<i>name</i> <b>[required]</b></dt> 
<dd>Output table name</dd> 
<dt><b>where</b>=<i>sql_query</i></dt> 
<dd>WHERE conditions of SQL statement without ’where’ keyword <br/> Example: income &lt; 1000 and population &gt;= 10000</dd> 
<dt><b>select</b>=<i>string</i></dt> 
<dd>Full select statement (only, if ’from_table’ and ’where’ is not used) <br/> E.g.: SELECT dedek FROM starobince WHERE obec = ’Frimburg’</dd>
</dl><h2>DESCRIPTION</h2>
<p><i>db.copy</i> allows the user to copy a table between two databases. Databases can be connected through different drivers (see examples below).</p> <h2>NOTES</h2>
<p>Attribute tables can be copied using <i>db.copy</i> and, when to be associated to a vector map, assigned to the map with <i>v.db.connect</i>. Current connection settings are saved in the file <i>$LOCATION/vector_map/dbln</i>.</p> <h2>EXAMPLES</h2> <h3>From DBF to PostgreSQL</h3>
<p><i>Storing table ’geonames.dbf’ (in current directory) into PostgreSQL</i> <i>through ODBC:</i> <br/>
</p>
<pre>db.copy from_driver=dbf from_database=’$GISDBASE/$LOCATION_NAME/PERMANENT/dbf’ \
  from_table=geonames to_driver=pg to_database=&quot;host=pgserver,dbname=testdb&quot; \
  to_table=geonames
</pre> <h3>From PostgreSQL to DBF</h3>
<pre>db.copy from_driver=pg  from_database=&quot;host=pgserver.example.org,dbname=testdb&quot; \
  from_table=origtable to_driver=dbf \
  to_database=’$GISDBASE/$LOCATION_NAME/$MAPSET/dbf’ to_table=origtable
</pre> <h3>From PostgreSQL to PostgreSQL with condition</h3>
<pre>db.copy from_driver=pg  from_database=&quot;host=localhost,dbname=testdb&quot; \
  from_table=geonames to_driver=pg to_database=&quot;host=localhost,dbname=testdb&quot; \
  to_table=selection where=&quot;cat &lt; 500&quot;
</pre> <h3>From DBF to SQLite</h3>
<pre>db.copy from_driver=dbf from_database=’$GISDBASE/$LOCATION_NAME/PERMANENT/dbf’ \
   from_table=geonames_features to_driver=sqlite \
   to_database=’$GISDBASE/$LOCATION_NAME/$MAPSET/sqlite/sqlite.db’ to_table=geonames_features
# convenient viewer:
sqlitebrowser $HOME/grassdata/nc_spm_08/user1/sqlite/sqlite.db
</pre> <h3>From SQLite to DBF</h3>
<pre>db.copy from_driver=sqlite from_database=’$GISDBASE/$LOCATION_NAME/$MAPSET/sqlite/sqlite.db’ \
   from_table=ammprv to_driver=dbf to_database=’$GISDBASE/$LOCATION_NAME/$MAPSET/dbf/’ \
   to_table=ammprv
</pre> <h2>SEE ALSO</h2>
<p><i></i> <i>db.connect,</i> <i>db.drivers,</i> <i>db.login,</i> <i>v.db.connect,</i> <i>v.clean</i> <i></i></p>
<p>GRASS SQL interface</p> <h2>AUTHOR</h2>
<p>Radim Blazek, ITC-irst, Trento, Italy</p> <h2>SOURCE CODE</h2>
<p>Available at: db.copy source code (history)</p>
<p>Latest change: Friday Feb 07 19:16:09 2025 in commit: a82a39f673b97fafcfce1604dc3e6015cb96487a</p>
<p>Main index | Database index | Topics index | Keywords index | Graphical index | Full index</p>
<p>© 2003-2026 GRASS Development Team, GRASS 8.5.0 Reference Manual</p>
