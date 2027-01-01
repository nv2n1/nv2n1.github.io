---
title: "db.createdb(1)"
name: "db-createdb"
section: "1"
letter: "d"
url: "/docs/linux/man/1-db-createdb/"
description: "db.createdb – Creates an empty database."
---

<p><i></i><b>db.createdb</b> - Creates an empty database.</p> <h2>KEYWORDS</h2>
<p>database, attribute table, SQL</p> <h2>SYNOPSIS</h2>
<p>db.createdb db.createdb --help db.createdb driver=name database=name [--help] [--verbose] [--quiet] [--ui]</p><h3>Flags:</h3><dl> 
<dt><b>--help</b></dt> 
<dd>Print usage summary</dd> 
<dt><b>--verbose</b></dt> 
<dd>Verbose module output</dd> 
<dt><b>--quiet</b></dt> 
<dd>Quiet module output</dd> 
<dt><b>--ui</b></dt> 
<dd>Force launching GUI dialog</dd>
</dl><h3>Parameters:</h3><dl> 
<dt><b>driver</b>=<i>name</i> <b>[required]</b></dt> 
<dd>Name of database driver <br/> Options: <i>dbf, mysql, odbc, ogr, pg, sqlite</i> <br/> Default: <i>sqlite</i></dd> 
<dt><b>database</b>=<i>name</i> <b>[required]</b></dt> 
<dd>Name of database</dd>
</dl><h2>DESCRIPTION</h2>
<p><i>db.createdb</i> allows the user to create a new empty database through different drivers. A working database connection needs to be established, see <i>db.login</i>.</p>
<p>Currently only SQLite and PostgreSQL database drivers are supported.</p> <h2>EXAMPLES</h2> <h3>Create a new SQLite file-based database</h3>
<p>Note that the standard GRASS SQLite database is by default generated in the user’s current mapset. This example shows an out-of-mapset database file creation: <br/>
</p>
<pre>db.createdb driver=sqlite database=/opt/sqlite.db
</pre> <h3>Create a new PostgreSQL database</h3>
<p>Create a new PostgreSQL database (after the PostgreSQL connection got established through the <i>pg</i> driver): <br/>
</p>
<pre>db.createdb driver=pg database=grassdb
</pre>
<p>Create a new PostgreSQL database (after the PostgreSQL connection got established through the <i>odbc</i> driver): <br/>
</p>
<pre>db.createdb driver=odbc database=grassdb
</pre> <h2>TODO</h2>
<p>Support other database drivers, too.</p> <h2>SEE ALSO</h2>
<p><i></i> <i>db.columns,</i> <i>db.connect,</i> <i>db.describe,</i> <i>db.drivers,</i> <i>db.dropdb,</i> <i>db.droptable,</i> <i>db.execute,</i> <i>db.login,</i> <i>db.tables</i> <i></i></p>
<p>GRASS SQL interface</p> <h2>AUTHORS</h2>
<p>Radim Blazek, ITC-Irst, Trento, Italy <br/> SQLite and PostgreSQL support by Martin Landa, Czech Technical University in Prague, Czech Republic</p> <h2>SOURCE CODE</h2>
<p>Available at: db.createdb source code (history)</p>
<p>Latest change: Friday Aug 08 09:39:19 2025 in commit: ed72c71d8580e872cd6fd345c84a15c324764465</p>
<p>Main index | Database index | Topics index | Keywords index | Graphical index | Full index</p>
<p>© 2003-2026 GRASS Development Team, GRASS 8.5.0 Reference Manual</p>
