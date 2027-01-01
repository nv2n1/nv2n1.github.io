---
title: "tdb_fetch(3)"
name: "tdb_fetch"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tdb_fetch/"
description: "tdb_fetch – fetch a record from a tdb database"
---

<p>tdb_fetch – fetch a record from a tdb database</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;tdb.h&gt;
TDB_DATA tdb_fetch(TDB_CONTEXT *tdb, TDB_DATA key);</code></pre><h2>DESCRIPTION</h2>
<p>Fetch the record from the <i>tdb</i> database whose key matches <i>key</i> , a lump of data that is used as the index into the database.</p>
<p>The TDB_DATA structure used for both the key and the return value is defined as:</p>
 <pre>typedef struct {
	char *dptr;
	size_t dsize;
} TDB_DATA;</pre> <h2>RETURN VALUE</h2>
<p>If the call succeeds, then a TDB_DATA structure is returned with the <i>dptr</i> structure filled in. If the call fails then <i>dptr</i> will be set to NULL.</p>
<p><b>NOTE:</b> The caller is responsible for freeing the data pointed to by <i>dptr.</i></p> <h2>AUTHORS</h2>
<p>Software: Andrew Tridgell &lt;tridge@linuxcare.com&gt; and Luke Kenneth Casson Leighton Man page: Ben Woodard &lt;ben@valinux.com&gt;</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-gdbm/">gdbm</a></b>(3), <b>tdb(3)</b></p>
