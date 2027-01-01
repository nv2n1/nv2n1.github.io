---
title: "tdb_traverse(3)"
name: "tdb_traverse"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tdb_traverse/"
description: "tdb_traverse – visit every element in a tdb database"
---

<p>tdb_traverse – visit every element in a tdb database</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;tdb.h&gt;
int tdb_traverse(TDB_CONTEXT *tdb, 
        int (*fn)(TDB_CONTEXT *,TDB_DATA,TDB_DATA,void *),
        void *state);</code></pre><h2>DESCRIPTION</h2>
<p><i>tdb_traverse is the only sure way to visit all the items within a</i> given database, <i>tdb</i> Because this function has intimate knowledge of the internals of the database, it is able to cope with writers touching the database at the same time it is trying to traverse it.</p>
<p>If <i>fn</i> is supplied it will be called with the <i>state parameter</i> for each element in the database, as the forth argument. The First argument is the database <i>tdb</i> the second is the key and the third is the data. If this function call returns anything but 0, the traversal will stop. Unlike in tdb_fetch() the programmer is not required to free either the pointer from either the key or data parameters that are passed into the function. The <i>fn</i> function should have the prototype:</p>
<pre>int (*tdb_traverse_func)(TDB_CONTEXT *, TDB_DATA, TDB_DATA, void *);</pre>
<p>Calling tdb_traverse with a NULL <i>fn</i> parameter is the appropriate way to count the number of elements in the database.</p> <h2>RETURN VALUE</h2>
<p>The return value is the number of elements traversed or -1 if there was an error.</p> <h2>AUTHORS</h2>
<p>Software: Andrew Tridgell &lt;tridge@linuxcare.com&gt; and Luke Kenneth Casson Leighton Man page: Ben Woodard &lt;ben@valinux.com&gt;</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-gdbm/">gdbm</a></b>(3), <b>tdb(3)</b></p>
