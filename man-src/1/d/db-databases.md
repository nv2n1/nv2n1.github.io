---
title: "db.databases(1)"
name: "db-databases"
section: "1"
letter: "d"
url: "/docs/linux/man/1-db-databases/"
description: "db.databases – Lists all databases for a given driver and location."
---

<p><i></i><b>db.databases</b> - Lists all databases for a given driver and location.</p> <h2>KEYWORDS</h2>
<p>database, attribute table, SQL</p> <h2>SYNOPSIS</h2>
<p>db.databases db.databases --help db.databases [driver=name] [location=name] [--help] [--verbose] [--quiet] [--ui]</p><h3>Flags:</h3><dl> 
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
<dt><b>location</b>=<i>name</i></dt> 
<dd>Location <br/> Path for SQLite driver, or connection string for PostgreSQL driver</dd>
</dl><h2>DESCRIPTION</h2>
<p><i>db.databases</i> lists all databases for a given <b>driver</b> and optionally <b>location</b>.</p> <h2>NOTES</h2>
<p>Currently supported database drivers are <i>SQLite</i>, <i>PostgreSQL</i>, and <i>ODBC</i>.</p>
<p>Default <b>location</b> for SQLite driver is the full path for the current mapset. For PostgreSQL driver it’s empty connection string.</p> <h2>EXAMPLES</h2>
<p>List SQLite databases in the current mapset: <br/>
</p>
<pre>db.databases driver=sqlite
</pre>
<p>List SQLite databases in a given directory: <br/>
</p>
<pre>db.databases driver=sqlite location=/opt/sqlite
</pre>
<p>List PostgreSQL databases from database server running on given port: <br/>
</p>
<pre>db.databases driver=pg location=&quot;host=server_name port=5333&quot;
</pre> <h2>SEE ALSO</h2>
<p><i></i> <i>db.columns,</i> <i>db.describe,</i> <i>db.drivers,</i> <i>db.execute,</i> <i>db.login,</i> <i>db.tables</i> <i></i></p>
<p>GRASS SQL interface</p> <h2>AUTHORS</h2>
<p>Radim Blazek, ITC-Irst, Trento, Italy <br/> Updated for GRASS 7 by Martin Landa, Czech Technical University in Prague, Czech Republic</p> <h2>SOURCE CODE</h2>
<p>Available at: db.databases source code (history)</p>
<p>Latest change: Friday Feb 07 19:16:09 2025 in commit: a82a39f673b97fafcfce1604dc3e6015cb96487a</p>
<p>Main index | Database index | Topics index | Keywords index | Graphical index | Full index</p>
<p>© 2003-2026 GRASS Development Team, GRASS 8.5.0 Reference Manual</p>
