---
title: "db.droptable(1)"
name: "db-droptable"
section: "1"
letter: "d"
url: "/docs/linux/man/1-db-droptable/"
description: "db.droptable – Drops an attribute table."
---

<p><i></i><b>db.droptable</b> - Drops an attribute table.</p> <h2>KEYWORDS</h2>
<p>database, attribute table</p> <h2>SYNOPSIS</h2>
<p>db.droptable db.droptable --help db.droptable [-f] [driver=name] [database=name] table=name [--help] [--verbose] [--quiet] [--ui]</p><h3>Flags:</h3><dl> 
<dt><b>-f</b></dt> 
<dd>Force removal (required for actual deletion of files)</dd> 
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
<dd>Name of database driver <br/> If not given then default driver is used</dd> 
<dt><b>database</b>=<i>name</i></dt> 
<dd>Name of database <br/> If not given then default database is used</dd> 
<dt><b>table</b>=<i>name</i> <b>[required]</b></dt> 
<dd>Name of table to drop</dd>
</dl><h2>DESCRIPTION</h2>
<p><i>db.droptable</i> drops an attribute table. If the <b>-f</b> force flag is not given then nothing is removed, instead a preview of the action to be taken is printed.</p> <h2>NOTES</h2>
<p><i>db.droptable</i> is a front-end to <i>db.execute</i> to allow easier usage. To some extent it is verified if the table is connected to a vector map to avoid accidental table removal.</p> <h2>EXAMPLES</h2> <h3>Removing an attribute table from default database</h3>
<pre># show default database
db.connect -p
# show available tables
db.tables -p
# this will show what would happen
db.droptable table=sometable
# actually drop the table
db.droptable -f table=sometable
</pre> <h3>Removing an attribute table from given database</h3>
<p><i>db.droptable</i> allows defining optionally <b>driver</b> and <b>database</b> options different from default connection settings (db.connect -p). <br/>
</p>
<pre># drop the table from SQLite database
db.droptable -f table=sometable driver=sqlite database=/opt/sqlite.db
</pre> <h2>SEE ALSO</h2>
<p><i></i> <i>db.dropdb,</i> <i>db.dropcolumn,</i> <i>db.execute,</i> <i>db.login,</i> <i>db.connect,</i> <i>db.tables,</i> <i>db.describe,</i> <i>v.db.droptable,</i> <i></i></p>
<p>GRASS SQL interface</p> <h2>AUTHORS</h2>
<p>Markus Neteler <br/> Driver and database options added by Martin Landa, Czech Technical University in Prague, Czech Republic</p> <h2>SOURCE CODE</h2>
<p>Available at: db.droptable source code (history)</p>
<p>Latest change: Wednesday Mar 12 22:27:28 2025 in commit: 0095480779ff07f10b76a859388850c52b9dccbd</p>
<p>Main index | Database index | Topics index | Keywords index | Graphical index | Full index</p>
<p>© 2003-2026 GRASS Development Team, GRASS 8.5.0 Reference Manual</p>
