---
title: "tdb_close(3)"
name: "tdb_close"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tdb_close/"
description: "tdb_close – close a tdb database"
---

<p>tdb_close – close a tdb database</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;tdb.h&gt;
int tdb_close(TDB_CONTEXT *tdb);</code></pre><h2>DESCRIPTION</h2>
<p>Closes a TDB database and frees memory any memory that was used.</p> <h2>RETURN VALUE</h2>
<p>Returns zero on success and -1 on failure.</p> <h2>AUTHORS</h2>
<p>Software: Andrew Tridgell and Luke Kenneth Casson Leighton Man page: Ben Woodard &lt;ben@valinux.com&gt;</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-gdbm/">gdbm</a></b>(3), <b>tdb(3)</b></p>
