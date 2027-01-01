---
title: "db.test(1)"
name: "db-test"
section: "1"
letter: "d"
url: "/docs/linux/man/1-db-test/"
description: "db.test – Test database driver, database must exist and set by db.connect."
---

<p><i></i><b>db.test</b> - Test database driver, database must exist and set by db.connect.</p> <h2>KEYWORDS</h2>
<p>database, attribute table</p> <h2>SYNOPSIS</h2>
<p>db.test db.test --help db.test test=string [--help] [--verbose] [--quiet] [--ui]</p><h3>Flags:</h3><dl> 
<dt><b>--help</b></dt> 
<dd>Print usage summary</dd> 
<dt><b>--verbose</b></dt> 
<dd>Verbose module output</dd> 
<dt><b>--quiet</b></dt> 
<dd>Quiet module output</dd> 
<dt><b>--ui</b></dt> 
<dd>Force launching GUI dialog</dd>
</dl><h3>Parameters:</h3><dl> 
<dt><b>test</b>=<i>string</i> <b>[required]</b></dt> 
<dd>Test name <br/> Options: <i>test1</i></dd>
</dl><h2>DESCRIPTION</h2>
<p><i>db.test</i> tests database driver and database server running set of SQL queries. Database must exist and connection must be set by <i>db.connect</i>.</p> <h2>EXAMPLE</h2>
<p>Test current SQL backend driver:</p>

<pre>db.connect -p
db.test test=test1
</pre> <h2>SEE ALSO</h2>
<p><i></i> <i>GRASS SQL interface,</i> <i>db.connect,</i> <i>db.describe,</i> <i>db.drivers</i> <i></i></p> <h2>AUTHOR</h2>
<p>Radim Blazek</p> <h2>SOURCE CODE</h2>
<p>Available at: db.test source code (history)</p>
<p>Latest change: Friday Oct 10 10:16:04 2025 in commit: 85fa0b484faeb8ae27841cfbee90231c704a5272</p>
<p>Main index | Database index | Topics index | Keywords index | Graphical index | Full index</p>
<p>© 2003-2026 GRASS Development Team, GRASS 8.5.0 Reference Manual</p>
