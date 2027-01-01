---
title: "db.columns(1)"
name: "db-columns"
section: "1"
letter: "d"
url: "/docs/linux/man/1-db-columns/"
description: "db.columns – List all columns for a given table."
---

<p><i></i><b>db.columns</b> - List all columns for a given table.</p> <h2>KEYWORDS</h2>
<p>database, attribute table</p> <h2>SYNOPSIS</h2>
<p>db.columns db.columns --help db.columns [-e] table=name [driver=name] [database=name] [separator=character] format=name [--help] [--verbose] [--quiet] [--ui]</p><h3>Flags:</h3><dl> 
<dt><b>-e</b></dt> 
<dd>Print type information about the columns <br/> Print the name and the type of all the columns for a given table.</dd> 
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
<dd>Name of attribute table</dd> 
<dt><b>driver</b>=<i>name</i></dt> 
<dd>Name of database driver <br/> Options: <i>dbf, mysql, odbc, ogr, pg, sqlite</i> <br/> Default: <i>sqlite</i></dd> 
<dt><b>database</b>=<i>name</i></dt> 
<dd>Name of database <br/> Default: <i>$GISDBASE/$LOCATION_NAME/$MAPSET/sqlite/sqlite.db</i></dd> 
<dt><b>separator</b>=<i>character</i></dt> 
<dd>Field separator <br/> Special characters: pipe, comma, space, tab, newline</dd> 
<dt><b>format</b>=<i>name</i> <b>[required]</b></dt> 
<dd>Output format <br/> Options: <i>plain, csv, json, list</i> <br/> Default: <i>plain</i> <br/> <b>plain</b>: Configurable plain text output <br/> <b>csv</b>: CSV (Comma Separated Values) <br/> <b>json</b>: JSON (JavaScript Object Notation) <br/> <b>list</b>: Output in list format</dd>
</dl><h2>DESCRIPTION</h2>
<p><i>db.columns</i> lists all columns for a give table. Connection to databases are supported through dbf, shp, odbc and pg drivers.</p> <h2>NOTE</h2>
<p>If parameters for database connection are already set with db.connect, they are taken as default values and do not need to be specified each time.</p> <h2>EXAMPLES</h2> <h3>List columns of a PostgreSQL attribute table</h3>
<pre>db.columns table=zipcodes_wake driver=pg database=grassdb
</pre>
<p><i>If the database parameters are already set, the columns can be listed</i> <i>directly</i> <br/>
</p>
<pre>db.columns table=zipcodes_wake
</pre> <h3>List columns from Shape file with DBF attribute table</h3>
<pre>db.columns table=zipcodes_wake driver=dbf database=/grassdata/nc_spm_08/PERMANENT/dbf/
</pre> <h3>List columns of table in SQLite database</h3>
<p>Note that the SQLite backend is the default setting. <br/>
</p>
<pre>db.columns driver=sqlite table=archsites database=’$GISDBASE/$LOCATION_NAME/$MAPSET/sqlite/sqlite.db’
</pre> <h2>SEE ALSO</h2>
<p><i></i> <i>db.connect,</i> <i>db.describe,</i> <i>db.drivers,</i> <i>db.droptable,</i> <i>db.execute,</i> <i>db.login,</i> <i>db.tables,</i> <i>GRASS SQL interface</i> <i></i></p>
<p>GRASS SQL interface</p> <h2>AUTHOR</h2>
<p>Radim Blazek, ITC-Irst, Trento, Italy</p> <h2>SOURCE CODE</h2>
<p>Available at: db.columns source code (history)</p>
<p>Latest change: Saturday Jan 31 03:52:33 2026 in commit: 5dd1f9083055d3047f66dba6c3aec01c50dbdf2d</p>
<p>Main index | Database index | Topics index | Keywords index | Graphical index | Full index</p>
<p>© 2003-2026 GRASS Development Team, GRASS 8.5.0 Reference Manual</p>
