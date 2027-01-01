---
title: "tdb_chainlock(3)"
name: "tdb_chainlock"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tdb_chainlock/"
description: "tdb_chainlock – lock a group of keys tdb_chainunlock - unlock a previously locked group of keys"
---

<p>tdb_chainlock – lock a group of keys tdb_chainunlock - unlock a previously locked group of keys</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;tdb.h&gt;
int tdb_chainlock(TDB_CONTEXT *tdb, TDB_DATA key);
void tdb_chainunlock(TDB_CONTEXT *tdb, TDB_DATA key);</code></pre><h2>DESCRIPTION</h2>
<p><i>tdb_chainlock</i> is a low-level function used to lock a particular key (and a number of other keys) without any checking: any other process attempting to perform tdb operations on those keys will block until <i>tdb_chainunlock</i> is called.</p> <h2>NOTES</h2>
<p>It is the user's responsibility to ensure that they do not deadlock the database using these functions: something which is impossible using the other access functions.</p> <h2>RETURN VALUE</h2>
<p>A return value of 0 indicates success and -1 indicates failure.</p> <h2>AUTHORS</h2>
<p>Software: Andrew Tridgell &lt;tridge@linuxcare.com&gt; Man page: Rusty.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-gdbm/">gdbm</a></b>(3), <b>tdb</b>(3), <b>tdb_lockall</b>(3).</p>
