---
title: "db.tables(1)"
name: "db-tables"
section: "1"
letter: "d"
url: "/docs/linux/man/1-db-tables/"
description: "db.tables – Lists all tables for a given database."
---

<p><i></i><b>db.tables</b> - Lists all tables for a given database.</p> <h2>KEYWORDS</h2>
<p>database, attribute table</p> <h2>SYNOPSIS</h2>
<p>db.tables db.tables --help db.tables [-ps] [driver=name] [database=name] [--help] [--verbose] [--quiet] [--ui]</p><h3>Flags:</h3><dl> 
<dt><b>-p</b></dt> 
<dd>Print tables and exit</dd> 
<dt><b>-s</b></dt> 
<dd>System tables instead of user tables</dd> 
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
</dl><h2>DESCRIPTION</h2>
<p><i>db.tables</i> lists all tables for a given database.</p> <h2>NOTE</h2>
<p>If parameters for database connection are already set with db.connect, they are taken as default values and do not need to be specified each time.</p> <h2>EXAMPLES</h2> <h3>List all tables if database connection is already set</h3>
<pre>db.tables -p
</pre> <h3>List all DBF tables</h3>
<pre>db.tables driver=dbf database=/grassdata/nc_spm_08/user1/PERMANENT/dbf
</pre> <h3>List all tables in SQLite database (note that this is the default setting)</h3>
<pre>db.tables -p driver=sqlite database=’$GISDBASE/$LOCATION_NAME/$MAPSET/sqlite/sqlite.db’
</pre> <h2>SEE ALSO</h2>
<p><i></i> <i>db.columns,</i> <i>db.droptable,</i> <i>db.login,</i> <i>db.execute,</i> <i>GRASS SQL interface</i> <i></i></p> <h2>AUTHOR</h2>
<p>Unknown</p> <h2>SOURCE CODE</h2>
<p>Available at: db.tables source code (history)</p>
<p>Latest change: Saturday Mar 01 15:13:00 2025 in commit: 45f0c946963404fa7769228aaa95f2202cff977e</p>
<p>Main index | Database index | Topics index | Keywords index | Graphical index | Full index</p>
<p>© 2003-2026 GRASS Development Team, GRASS 8.5.0 Reference Manual</p>
