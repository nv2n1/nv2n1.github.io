---
title: "tdb_exists(3)"
name: "tdb_exists"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tdb_exists/"
description: "tdb_exists – check for the existence of a record in a tdb database"
---

<p>tdb_exists – check for the existence of a record in a tdb database</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;tdb.h&gt;
int tdb_exists(TDB_CONTEXT *tdb, TDB_DATA key);</code></pre><h2>DESCRIPTION</h2>
<p>Test to see if a key exists. <i>tdb</i> is a pointer returned by <b>tdb_open</b> and <i>key</i> is a lump of data that is used as the index into the database. The TDB_DATA structure is defined as:</p>
 <pre>typedef struct {
	char *dptr;
	size_t dsize;
} TDB_DATA;</pre> <h2>RETURN VALUE</h2>
<p>If the key is found, 1 is returned; otherwise 0 is returned.</p> <h2>AUTHORS</h2>
<p>Software: Andrew Tridgell &lt;tridge@linuxcare.com&gt; and Luke Kenneth Casson Leighton Man page: Ben Woodard &lt;ben@valinux.com&gt;</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-gdbm/">gdbm</a></b>(3), <b>tdb(3)</b></p>
