---
title: "db.dropdb(1)"
name: "db-dropdb"
section: "1"
letter: "d"
url: "/docs/linux/man/1-db-dropdb/"
description: "db.dropdb – Removes an existing database."
---

<p><i></i><b>db.dropdb</b> - Removes an existing database.</p> <h2>KEYWORDS</h2>
<p>database, attribute table, SQL</p> <h2>SYNOPSIS</h2>
<p>db.dropdb db.dropdb --help db.dropdb driver=name database=name [--help] [--verbose] [--quiet] [--ui]</p><h3>Flags:</h3><dl> 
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
<p><i>db.dropdb</i> removes an existing database using given database <b>driver</b>. Currently only SQLite and PostgreSQL database drivers are supported.</p> <h2>EXAMPLES</h2> <h3>Drop (delete) an existing database connected through SQLite driver</h3>
<p>Note that the standard GRASS SQLite database is by default found in the user’s current mapset. This example shows an out-of-mapset database removal: <br/>
</p>
<pre>db.dropdb driver=sqlite database=/opt/sqlite.db
</pre> <h3>Drop an existing database connected through PostgreSQL driver</h3>
<pre>db.dropdb driver=pg database=grassdb
</pre> <h2>TODO</h2>
<p>Support other database drivers, too.</p> <h2>SEE ALSO</h2>
<p><i></i> <i>db.createdb,</i> <i>db.describe,</i> <i>db.droptable,</i> <i>db.execute,</i> <i>db.login,</i> <i>db.tables</i> <i></i></p>
<p>GRASS SQL interface</p> <h2>AUTHORS</h2>
<p>Radim Blazek, ITC-Irst, Trento, Italy <br/> SQLite and PostgreSQL support by Martin Landa, Czech Technical University in Prague, Czech Republic</p> <h2>SOURCE CODE</h2>
<p>Available at: db.dropdb source code (history)</p>
<p>Latest change: Friday Aug 08 09:39:19 2025 in commit: ed72c71d8580e872cd6fd345c84a15c324764465</p>
<p>Main index | Database index | Topics index | Keywords index | Graphical index | Full index</p>
<p>© 2003-2026 GRASS Development Team, GRASS 8.5.0 Reference Manual</p>
