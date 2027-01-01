---
title: "v.db.connect(1)"
name: "v-db-connect"
section: "1"
letter: "v"
url: "/docs/linux/man/1-v-db-connect/"
description: "v.db.connect – Prints/sets DB connection for a vector map to attribute table."
---

<p><i></i><b>v.db.connect</b> - Prints/sets DB connection for a vector map to attribute table.</p> <h2>KEYWORDS</h2>
<p>vector, attribute table, database, layer</p> <h2>SYNOPSIS</h2>
<p>v.db.connect v.db.connect --help v.db.connect [-pgcd] map=name [driver=name] [database=name] [table=name] [key=name] [layer=string] [separator=character] [format=name] [--overwrite] [--help] [--verbose] [--quiet] [--ui]</p><h3>Flags:</h3><dl> 
<dt><b>-p</b></dt> 
<dd>Print all map connection parameters and exit</dd> 
<dt><b>-g</b></dt> 
<dd>Print all map connection parameters in a legacy format [deprecated] <br/> Order: layer[/layer name] table key database driverThis flag is deprecated and will be removed in a future release. Use format=csv instead.</dd> 
<dt><b>-c</b></dt> 
<dd>Print types/names of table columns for specified layer and exit</dd> 
<dt><b>-d</b></dt> 
<dd>Delete connection for certain layer (not the table)</dd> 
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
<dt><b>map</b>=<i>name</i> <b>[required]</b></dt> 
<dd>Name of vector map <br/> Or data source for direct OGR access</dd> 
<dt><b>driver</b>=<i>name</i></dt> 
<dd>Name of database driver <br/> Options: <i>dbf, mysql, odbc, ogr, pg, sqlite</i> <br/> Default: <i>sqlite</i></dd> 
<dt><b>database</b>=<i>name</i></dt> 
<dd>Name of database <br/> Default: <i>$GISDBASE/$LOCATION_NAME/$MAPSET/sqlite/sqlite.db</i></dd> 
<dt><b>table</b>=<i>name</i></dt> 
<dd>Name of attribute table</dd> 
<dt><b>key</b>=<i>name</i></dt> 
<dd>Name of key column <br/> Must refer to an integer column <br/> Default: <i>cat</i></dd> 
<dt><b>layer</b>=<i>string</i></dt> 
<dd>Layer number or name <br/> Format: layer number[/layer name] <br/> Default: <i>1</i></dd> 
<dt><b>separator</b>=<i>character</i></dt> 
<dd>Field separator for printing output <br/> Special characters: pipe, comma, space, tab, newline</dd> 
<dt><b>format</b>=<i>name</i></dt> 
<dd>Output format <br/> Options: <i>plain, csv, json</i> <br/> <b>plain</b>: Human readable text output <br/> <b>csv</b>: CSV (Comma Separated Values) <br/> <b>json</b>: JSON (JavaScript Object Notation)</dd>
</dl><h2>DESCRIPTION</h2>
<p><i>v.db.connect</i> prints or sets database connection for a vector map. The user can add or remove link to attribute table on the certain layer.</p> <h2>NOTE</h2>
<p>Connection information (driver, database, table, key) is stored for each map, in the file <br/>
</p>
<pre>&lt;database&gt;/&lt;project&gt;/&lt;mapset&gt;/vector/&lt;map&gt;/dbln
</pre>
<p>If parameters for database connection are already set with db.connect, they are taken as default values and do not need to be specified each time.</p>
<p>When printing database connection (<i>p</i> or <i>g</i> flag) the parameter <i>layer</i> is ignored, i.e. <b>all</b> connections are printed to the output.</p>
<p><b>Attention:</b> Removing a vector map will also delete all tables linked to it! If you use v.db.connect to link further tables to your map, it is advisable to make a copy from those tables first and connect the copied tables to the vector map (see also v.overlay).</p> <h2>EXAMPLE</h2>
<p>Note: The default database backend setting is SQLite.</p> <h3>Print database connection</h3>
<p>Print all database connection parameters for vector map. <br/>
</p>
<pre>v.db.connect -p map=roads
</pre>
<p>Print column types and names of table linked to vector map. <br/>
</p>
<pre>v.db.connect -c map=roads
</pre> <h3>Connect vector map to database (DBF driver)</h3>
<p>Connect vector map to DBF table without or with variables. <br/>
</p>
<p>Using default DB connection: <br/>
</p>
<pre>v.db.connect map=vectormap table=table
</pre>
<p>Using hardcoded path to DBF directory (not recommended): <br/>
</p>
<pre>v.db.connect map=vectormap table=table \
             database=/home/user/grassdata/spearfish60/PERMANENT/dbf
</pre>
<p>Using variable as DBF directory definition, single quotes must be used: <br/>
</p>
<pre>v.db.connect map=vectormap table=table \
             database=’$GISDBASE/$LOCATION_NAME/$MAPSET/dbf/’
</pre>
<p>Connect vector map layer 2 and key ID to database with variables (note: if needed, single quotes must be used for the <i>database</i> parameter): <br/>
</p>
<pre>v.db.connect map=vectormap table=table layer=2 key=ID
</pre> <h3>Connect vector map to database (SQLite driver)</h3>
<p>Very similar to DBF driver example above. <br/>
</p>
<pre>db.connect driver=sqlite database=’$GISDBASE/$LOCATION_NAME/$MAPSET/sqlite/sqlite.db’
db.tables -p
v.db.connect map=vectormap table=table driver=sqlite \
             database=’$GISDBASE/$LOCATION_NAME/$MAPSET/sqlite/sqlite.db’
v.db.connect -p map=vectormap
</pre> <h3>Connect vector map to database (MySQL driver)</h3>
<pre># note: connection which requires password
db.connect driver=mysql database=&quot;host=dbserver.foo.org,dbname=my_database&quot;
db.login user=joshua [password=xxx]
# ... or enter password interactively.
db.tables -p
# connect external table to layer 2:
v.db.connect map=my_map table=my_mysql_table key=baz layer=2
v.db.connect -p my_map
</pre> <h3>Connect vector map to database (PostgreSQL driver)</h3>
<pre># note: connection without password being asked
v.db.connect map=vectormap table=table layer=1 key=oid driver=pg \
             database=&quot;host=myserver.itc.it,dbname=mydb,user=name&quot; \
             table=mytable key=id
</pre> <h3>Store geometry in GRASS but attributes in PostgreSQL</h3>
<p>This example illustrates a mixed data storage with possibility to update attributes in an external PostgreSQL database: <br/>
</p>
<pre># Check current settings for attribute storage:
db.connect -p
# Import table from PostgreSQL to new map
# (NOTE: output map name needs to be different from table name in
#        case that GRASS is connected to PostgreSQL):
v.in.db driver=pg database=&quot;host=localhost,dbname=meteo&quot; \
        table=mytable x=lon y=lat key=cat out=mytable
v.db.connect map=mytable -p
# Cancel table connection between map and attribute table:
v.db.connect map=mytable -d
v.db.connect map=mytable -p
# Drop table which was replicated due to import:
db.tables -p
echo &quot;DROP TABLE mytable&quot; | db.execute
db.tables -p
# reconnect map to table in PostgreSQL:
v.db.connect map=mytable driver=pg database=&quot;host=localhost,dbname=meteo&quot; \
        table=mytable key=cat
# Now the geometry is stored in GRASS while the attributes are stored
# in PostgreSQL.
</pre>
<p>An alternative is to create a &quot;view&quot; of only ID, x, y [,z] columns and to use v.in.db on this view, then connect the original table to the geometry. This will be faster if the original table is very large.</p> <h3>Store geometry in GRASS but attributes in PostGIS</h3>
<p>This example illustrated a mixed data storage with possibility top update attributes in external PostGIS database: <br/>
</p>
<pre># Check current settings for attribute storage:
db.connect -p
# Import table from PostGIS to new map
# (NOTE: output map name needs to be different from table name in
#        case that GRASS is connected to PostGIS):
v.in.db driver=pg database=&quot;host=localhost,dbname=meteo&quot; \
        table=mytable x=&quot;x(geom)&quot; y=&quot;y(geom)&quot; key=cat out=mytable
v.db.connect map=mytable -p
# Cancel table connection between map and attribute table:
v.db.connect map=mytable -d
v.db.connect map=mytable -p
# Drop table which was replicated due to import:
db.tables -p
echo &quot;DROP TABLE mytable&quot; | db.execute
db.tables -p
# reconnect map to table in PostGIS:
v.db.connect map=mytable driver=pg database=&quot;host=localhost,dbname=meteo&quot; \
        table=mytable key=cat
# Now the geometry is stored in GRASS while the attributes are stored
# in PostGIS.
</pre> <h2>SEE ALSO</h2>
<p><i></i> <i>db.connect,</i> <i>db.copy,</i> <i>db.tables,</i> <i>v.db.addtable,</i> <i>v.db.droptable,</i> <i>v.db.addcolumn,</i> <i>v.db.dropcolumn,</i> <i>v.external,</i> <i>v.in.db,</i> <i>v.overlay</i> <i></i></p>
<p><i></i> <i>GRASS SQL interface</i> <i></i></p> <h2>AUTHOR</h2>
<p>Radim Blazek, ITC-Irst, Trento, Italy</p> <h2>SOURCE CODE</h2>
<p>Available at: v.db.connect source code (history)</p>
<p>Latest change: Saturday Dec 27 00:12:59 2025 in commit: 73206eb2adc9482d1d2ecfef35a169fb97f68609</p>
<p>Main index | Vector index | Topics index | Keywords index | Graphical index | Full index</p>
<p>© 2003-2026 GRASS Development Team, GRASS 8.5.0 Reference Manual</p>
