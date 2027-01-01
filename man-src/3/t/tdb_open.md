---
title: "tdb_open(3)"
name: "tdb_open"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tdb_open/"
description: "tdb_open – Open a tdb database."
---

<p>tdb_open – Open a tdb database.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;tdb.h&gt;
TDB_CONTEXT *tdb_open(const char *pathname, int hash_size,
        int tdb_flags, int open_flags, mode_t mode );</code></pre><h2>DESCRIPTION</h2>
<p>Open the database, creating it if necessary. The <i>hash</i> size is advisory, use zero for a default value. <i>tdb_flags</i> can be one of</p>
<dl> 
<dt><b>TDB_CLEAR_IF_FIRST</b></dt> 
<dd>Clear database if we are the only one with it open.</dd> 
<dt><b>TDB_INTERNAL</b></dt> 
<dd>Don't use a file, instead store the data in memory. The <i>pathname</i> , <i>open_flags</i> , and <i>mode</i> are ignored in this case. This is useful if you need a quick associative array or map.</dd> 
<dt><b>TDB_NOLOCK</b></dt> 
<dd>Don't do any locking (this is always turned on for read-only file descriptors)</dd> 
<dt><b>TDB_NOMMAP</b></dt> 
<dd>Don't use mmap.</dd> 
<dt><b>TDB_CONVERT</b></dt> 
<dd>Create a database in the reverse of native endian: normally when the database is created (or cleared with TDB_CLEAR_IF_FIRST), it is created in native endian order. This flag is set (or unset) automatically for existing databases.</dd>
</dl>
<p>The <i>open_flags</i> and <i>mode</i> are passed straight to the open call on the database file. A flags value of O_WRONLY is invalid.</p> <h2>RETURN VALUE</h2>
<p>On success a pointer to an opaque data structure, a TDB_CONTEXT is returned. On error a NULL is returned.</p> <h2>AUTHORS</h2>
<p>Software: Andrew Tridgell &lt;tridge@linuxcare.com&gt; and Luke Kenneth Casson Leighton Man page: Ben Woodard &lt;ben@valinux.com&gt;</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-open/">open</a></b>(2), <b><a href="/docs/linux/man/3-gdbm/">gdbm</a></b>(3), <b>tdb(3)</b></p>
