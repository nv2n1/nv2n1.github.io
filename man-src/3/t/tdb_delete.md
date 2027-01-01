---
title: "tdb_delete(3)"
name: "tdb_delete"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tdb_delete/"
description: "tdb_delete – delete a record from a tdb database"
---

<p>tdb_delete – delete a record from a tdb database</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;tdb.h&gt;
int tdb_delete(TDB_CONTEXT *tdb, TDB_DATA key);</code></pre><h2>DESCRIPTION</h2>
<p>Delete the record from the <i>tdb</i> database whose key matches <i>key</i> , a lump of data that is used as the index into the database. The TDB_DATA structure is defined as:</p>
 <pre>typedef struct {
	char *dptr;
	size_t dsize;
} TDB_DATA;</pre> <h2>RETURN VALUE</h2>
<p>A return value of 0 indicates success and -1 indicates failure.</p> <h2>AUTHORS</h2>
<p>Software: Andrew Tridgell &lt;tridge@linuxcare.com&gt; and Luke Kenneth Casson Leighton Man page: Ben Woodard &lt;ben@valinux.com&gt;</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-gdbm/">gdbm</a></b>(3), <b>tdb(3)</b></p>
