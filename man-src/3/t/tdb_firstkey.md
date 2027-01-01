---
title: "tdb_firstkey(3)"
name: "tdb_firstkey"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tdb_firstkey/"
description: "tdb_firstkey – return the key of the first record in a tdb database tdb_nextkey - return the key of next record in the tdb database"
---

<p>tdb_firstkey – return the key of the first record in a tdb database tdb_nextkey - return the key of next record in the tdb database</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;tdb.h&gt;
TDB_DATA tdb_firstkey(TDB_CONTEXT *tdb);
TDB_DATA tdb_nextkey(TDB_CONTEXT *tdb, TDB_DATA prev_key);</code></pre><h2>DESCRIPTION</h2>
<p><i>tdb_firstkey</i> fetches the key of the first entry in the <i>tdb</i> database. <i>tdb_nextkey</i> fetches the key of the entry immediately after <i>prev_key</i> in the database.</p>
<p>The TDB_DATA structure returned by both these functions is defined as:</p>
 <pre>typedef struct {
	char *dptr;
	size_t dsize;
} TDB_DATA;</pre> <p>The order in which this traverses the database is its own internal hash order. Do not expect the keys to be in any recognizably sorted order.</p>
<p>These functions are reliable even if other writers are accessing the database (or you are replacing or deleting elements as you traverse), except in the case of nested <i>tdb_firstkey</i> or <i>tdb_nextkey</i> calls. For example, the following outer traversal may fail to traverse all the elements, or may even traverse elements twice if other processes are manipulating the database:</p>
 <pre>	TDB_DATA i, j;
	for (i = tdb_firstkey(tdb); i.dptr; i = tdb_nextkey(tdb, i)) {
		for (j = tdb_firstkey(tdb); j.dptr; j = tdb_nextkey(tdb, j)) {
		...
		}
	}</pre> <p>If such behaviour is desired, use <i>tdb_traverse</i> instead.</p>
 <h2>RETURN VALUE</h2>
<p>If the call succeeds, then a TDB_DATA structure is returned with the <i>dptr</i> structure filled in. If the call fails or you have reached the end of the database then <i>dptr</i> will be set to NULL.</p>
<p><b>NOTE:</b> The caller is responsible for freeing the data pointed to by <i>dptr</i></p> <h2>AUTHORS</h2>
<p>Software: Andrew Tridgell &lt;tridge@linuxcare.com&gt; and Luke Kenneth Casson Leighton Man page: Ben Woodard &lt;ben@valinux.com&gt;</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-gdbm/">gdbm</a></b>(3), <b>tdb(3)</b></p>
