---
title: "db.dropcolumn(1)"
name: "db-dropcolumn"
section: "1"
letter: "d"
url: "/docs/linux/man/1-db-dropcolumn/"
description: "db.dropcolumn – Drops a column from selected attribute table."
---

<p><i></i><b>db.dropcolumn</b> - Drops a column from selected attribute table.</p> <h2>KEYWORDS</h2>
<p>database, attribute table</p> <h2>SYNOPSIS</h2>
<p>db.dropcolumn db.dropcolumn --help db.dropcolumn [-f] table=name column=name [database=name] [driver=name] [--help] [--verbose] [--quiet] [--ui]</p><h3>Flags:</h3><dl> 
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
<dt><b>table</b>=<i>name</i> <b>[required]</b></dt> 
<dd>Name of attribute table</dd> 
<dt><b>column</b>=<i>name</i> <b>[required]</b></dt> 
<dd>Name of attribute column</dd> 
<dt><b>database</b>=<i>name</i></dt> 
<dd>Name of database</dd> 
<dt><b>driver</b>=<i>name</i></dt> 
<dd>Name of database driver <br/> Options: <i>dbf, odbc, ogr, sqlite, pg</i></dd>
</dl><h2>DESCRIPTION</h2>
<p><i>db.dropcolumn</i> drops a column from an attribute table. If the <b>-f</b> force flag is not given then nothing is removed, instead a preview of the action to be taken is printed.</p> <h2>NOTES</h2>
<p><i>db.dropcolumn</i> is a front-end to <i>db.execute</i> to allow easier usage with a special workaround for the SQLite driver to support column drop also for SQLite tables.</p> <h2>EXAMPLE</h2>
<p>Dropping a column (North Carolina sample dataset):</p>

<pre># work on own copy
g.copy vect=roadsmajor,myroads
db.describe -c myroads
# only shows what would happen:
db.dropcolumn myroads column=SHAPE_LEN
# actually drops the column
db.dropcolumn -f myroads column=SHAPE_LEN
db.describe -c myroads
</pre> <h2>SEE ALSO</h2>
<p><i></i> <i>db.describe,</i> <i>db.droptable,</i> <i>db.execute,</i> <i>v.db.dropcolumn,</i> <i>GRASS SQL interface</i> <i></i></p> <h2>AUTHOR</h2>
<p>Markus Neteler</p> <h2>SOURCE CODE</h2>
<p>Available at: db.dropcolumn source code (history)</p>
<p>Latest change: Wednesday Mar 12 22:27:28 2025 in commit: 0095480779ff07f10b76a859388850c52b9dccbd</p>
<p>Main index | Database index | Topics index | Keywords index | Graphical index | Full index</p>
<p>© 2003-2026 GRASS Development Team, GRASS 8.5.0 Reference Manual</p>
