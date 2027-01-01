---
title: "tdb_store(3)"
name: "tdb_store"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tdb_store/"
description: "tdb_store – store a record in a tdb database."
---

<p>tdb_store – store a record in a tdb database.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;tdb.h&gt;
int tdb_store(TDB_CONTEXT *tdb, TDB_DATA key, TDB_DATA record, int flag);</code></pre><h2>DESCRIPTION</h2>
<p>Store a lump of data pointed to by <i>record</i> in the <i>tdb</i> database under the index pointed to by <i>key.</i> The TDB_DATA structure used by both <i>key</i> and <i>record</i> is defined as:</p>
 <pre>typedef struct {
	char *dptr;
	size_t dsize;
} TDB_DATA;</pre> <p>The <i>flag</i> determines the way that tdb_store behaves and can be any one of the following values.</p>
<dl> 
<dt><b>TDB_REPLACE</b></dt> 
<dd>Insert a record creating a new one or overwriting an existing one.</dd> 
<dt><b>TDB_INSERT</b></dt> 
<dd>Insert a new entry but refuse to overwrite an existing entry.</dd> 
<dt><b>TDB_MODIFY</b></dt> 
<dd>Replace an existing record with a new one. This will fail if, a record does not already exist.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>A return value of 0 indicates success and -1 indicates failure.</p> <h2>AUTHORS</h2>
<p>Software: Andrew Tridgell &lt;tridge@linuxcare.com&gt; and Luke Kenneth Casson Leighton Man page: Ben Woodard &lt;ben@valinux.com&gt;</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-gdbm/">gdbm</a></b>(3), <b>tdb(3)</b></p>
