---
title: "db.connect(1)"
name: "db-connect"
section: "1"
letter: "d"
url: "/docs/linux/man/1-db-connect/"
description: "db.connect – Prints/sets general DB connection for current mapset."
---

<p><i></i><b>db.connect</b> - Prints/sets general DB connection for current mapset.</p> <h2>KEYWORDS</h2>
<p>database, attribute table, connection settings</p> <h2>SYNOPSIS</h2>
<p>db.connect db.connect --help db.connect [-pgcd] [driver=name] [database=name] [schema=name] [group=string] format=name [--help] [--verbose] [--quiet] [--ui]</p><h3>Flags:</h3><dl> 
<dt><b>-p</b></dt> 
<dd>Print current connection parameters and exit</dd> 
<dt><b>-g</b></dt> 
<dd>Print current connection parameters using shell style and exit [deprecated] <br/> This flag is deprecated and will be removed in a future release. Use format=shell instead.</dd> 
<dt><b>-c</b></dt> 
<dd>Check connection parameters, set if uninitialized, and exit</dd> 
<dt><b>-d</b></dt> 
<dd>Set from default settings and exit <br/> Overwrite current settings if already initialized</dd> 
<dt><b>--help</b></dt> 
<dd>Print usage summary</dd> 
<dt><b>--verbose</b></dt> 
<dd>Verbose module output</dd> 
<dt><b>--quiet</b></dt> 
<dd>Quiet module output</dd> 
<dt><b>--ui</b></dt> 
<dd>Force launching GUI dialog</dd>
</dl><h3>Parameters:</h3><dl> 
<dt><b>driver</b>=<i>name</i></dt> 
<dd>Name of database driver <br/> Options: <i>dbf, mysql, odbc, ogr, pg, sqlite</i> <br/> Default: <i>sqlite</i></dd> 
<dt><b>database</b>=<i>name</i></dt> 
<dd>Name of database <br/> Default: <i>$GISDBASE/$LOCATION_NAME/$MAPSET/sqlite/sqlite.db</i></dd> 
<dt><b>schema</b>=<i>name</i></dt> 
<dd>Database schema <br/> Do not use this option if schemas are not supported by driver/database server</dd> 
<dt><b>group</b>=<i>string</i></dt> 
<dd>Default group of database users to which select privilege is granted</dd> 
<dt><b>format</b>=<i>name</i> <b>[required]</b></dt> 
<dd>Output format <br/> Options: <i>plain, shell, json</i> <br/> Default: <i>plain</i> <br/> <b>plain</b>: Plain text output <br/> <b>shell</b>: shell script style output <br/> <b>json</b>: JSON (JavaScript Object Notation)</dd>
</dl><h2>DESCRIPTION</h2>
<p><i>db.connect</i> allows the user to set database connection parameters. These parameters are then taken as default values by modules so that the user does not need to enter the parameters each time.</p>
<p>The default database backend in GRASS is SQLite (since version 7).</p> <h2>NOTES</h2>
<p>Values are stored in the mapset’s VAR file; the connection is not tested for validity.</p>
<p>The <b>-p</b> flag will display the current connection parameters.</p>
<p>The <b>-c</b> flag will silently check if the connection parameters have been set, and if not will set them to use GRASS’s default values. (useful in scripts before you attempt to create a new database table)</p>
<p>To connect a vector map to a database table, use <i>v.db.connect</i> or <i>v.db.addtable</i>.</p> <h2>EXAMPLES</h2> <h3>SQLite (default backend)</h3>
<p>Local storage: <br/>
</p>
<pre>db.connect -d
db.connect -p
db.tables -p
</pre>
<p>The SQLite database file is created automatically when used the first time.</p>
<p>See SQLite database driver for details.</p> <h3>PostgreSQL (local connection)</h3>
<p>Local storage, database tables stored in database &quot;mydb&quot; (may require the use of <i>db.login</i>): <br/>
</p>
<pre>db.connect driver=pg database=mydb
db.login user=myname pass=secret
db.connect -p
db.tables -p
</pre>
<p>See PostgreSQL database driver for details.</p> <h3>PostgreSQL (network connection)</h3>
<p>Network storage, database tables stored in database &quot;mydb&quot; (may require the use of <i>db.login</i>): <br/>
</p>
<pre>db.connect driver=pg database=mydb
db.login user=myname pass=secret host=myserver.com port=6666
db.connect -p
db.tables -p
</pre>
<p>See PostgreSQL database driver for details.</p> <h3>MySQL (local connection)</h3>
<p>Local storage, database tables stored in database &quot;mydb&quot; (may require the use of <i>db.login</i>): <br/>
</p>
<pre>db.connect driver=mysql database=mydb
db.login user=myname pass=secret
db.connect -p
db.tables -p
</pre>
<p>See MySQL database driver for details.</p> <h3>MySQL (network connection)</h3>
<p>Network storage, database tables stored in database &quot;mydb&quot; (may require the use of <i>db.login</i>): <br/>
</p>
<pre>db.connect driver=mysql database=mydb
db.login user=myname pass=secret host=myserver.com
db.connect -p
db.tables -p
</pre>
<p>See MySQL database driver for details.</p> <h3>ODBC</h3>
<p>Network storage, database tables stored in database &quot;mydb&quot; (may require the use of <i>db.login</i>): <br/>
</p>
<pre>db.connect driver=odbc database=mydb
db.login user=myname pass=secret
db.connect -p
db.tables -p
</pre>
<p>See ODBC database driver for details.</p> <h3>DBF (local, not recommended)</h3>
<p>Local storage (the dbf/ subdirectory in the mapset must exist or must be created by the user): <br/>
</p>
<pre>db.connect driver=dbf database=’$GISDBASE/$LOCATION_NAME/$MAPSET/dbf/’
db.tables -p
</pre>
<p>See DBF database driver for details.</p> <h2>SEE ALSO</h2>
<p><i></i> <i>db.columns,</i> <i>db.copy,</i> <i>db.drivers,</i> <i>db.login,</i> <i>db.tables,</i> <i>v.db.addtable,</i> <i>v.db.connect</i> <i></i></p>
<p>GRASS SQL interface</p> <h2>AUTHORS</h2>
<p>Main author: Radim Blazek, ITC-Irst, Trento, Italy <br/> GRASS 7 improvements: Martin Landa, Markus Metz</p> <h2>SOURCE CODE</h2>
<p>Available at: db.connect source code (history)</p>
<p>Latest change: Monday Nov 03 07:16:48 2025 in commit: c96796774942e46bbababcd652d3986d4e295665</p>
<p>Main index | Database index | Topics index | Keywords index | Graphical index | Full index</p>
<p>© 2003-2026 GRASS Development Team, GRASS 8.5.0 Reference Manual</p>
