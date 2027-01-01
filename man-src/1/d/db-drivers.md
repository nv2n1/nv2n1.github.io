---
title: "db.drivers(1)"
name: "db-drivers"
section: "1"
letter: "d"
url: "/docs/linux/man/1-db-drivers/"
description: "db.drivers – Lists all database drivers."
---

<p><i></i><b>db.drivers</b> - Lists all database drivers.</p> <h2>KEYWORDS</h2>
<p>database, connection settings</p> <h2>SYNOPSIS</h2>
<p>db.drivers db.drivers --help db.drivers [-fp] [--help] [--verbose] [--quiet] [--ui]</p><h3>Flags:</h3><dl> 
<dt><b>-f</b></dt> 
<dd>Full output</dd> 
<dt><b>-p</b></dt> 
<dd>Print drivers and exit</dd> 
<dt><b>--help</b></dt> 
<dd>Print usage summary</dd> 
<dt><b>--verbose</b></dt> 
<dd>Verbose module output</dd> 
<dt><b>--quiet</b></dt> 
<dd>Quiet module output</dd> 
<dt><b>--ui</b></dt> 
<dd>Force launching GUI dialog</dd>
</dl><h2>DESCRIPTION</h2>
<p><i>db.drivers</i> lists all database drivers (DBMI backends).</p> <h2>EXAMPLE</h2>
<p>Show all installed GRASS database drivers:</p>

<pre>db.drivers -p
pg
ogr
sqlite
dbf
</pre> <h2>SEE ALSO</h2>
<p><i></i> <i>db.connect,</i> <i>db.describe,</i> <i>db.droptable,</i> <i>db.execute,</i> <i>db.login,</i> <i>db.tables,</i> <i>GRASS SQL interface</i> <i></i></p> <h2>AUTHOR</h2>
<p>Radim Blazek, ITC-Irst, Trento, Italy</p> <h2>SOURCE CODE</h2>
<p>Available at: db.drivers source code (history)</p>
<p>Latest change: Friday Feb 07 19:16:09 2025 in commit: a82a39f673b97fafcfce1604dc3e6015cb96487a</p>
<p>Main index | Database index | Topics index | Keywords index | Graphical index | Full index</p>
<p>© 2003-2026 GRASS Development Team, GRASS 8.5.0 Reference Manual</p>
