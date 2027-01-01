---
title: "tdb_error(3)"
name: "tdb_error"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tdb_error/"
description: "tdb_error – return tdb database error state information. tdb_errorstr - return a printable string representing the error state of a tdb database"
---

<p>tdb_error – return tdb database error state information. tdb_errorstr - return a printable string representing the error state of a tdb	 database</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;tdb.h&gt;
enum TDB_ERROR tdb_error(TDB_CONTEXT *tdb);
char *tdb_errorstr(TDB_CONTEXT *tdb);</code></pre><h2>DESCRIPTION</h2>
<p><i>tdb_error returns the current error state of the</i> <i>tdb</i> database. <i>tdb_errorstr</i> returns a printable string that describes the error state of the database.</p> <h2>AUTHORS</h2>
<p>Software: Andrew Tridgell &lt;tridge@linuxcare.com&gt; and Luke Kenneth Casson Leighton Man page: Ben Woodard &lt;ben@valinux.com&gt;</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-gdbm/">gdbm</a></b>(3), <b>tdb(3)</b></p>
