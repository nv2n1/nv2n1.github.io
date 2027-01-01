---
title: "pg_getwal(1)"
name: "pg_getwal"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pg_getwal/"
description: "pg_getwal – retrieve a WAL file from a pg_receivewal archive"
---

<p>pg_getwal – retrieve a WAL file from a pg_receivewal archive</p> <h2>SYNOPSIS</h2>
<pre><code>pg_getwal /path/to/wal/%f %p</code></pre><h2>DESCRIPTION</h2>
<p><b>pg_getwal</b> retrieves and decompresses files from a WAL archive maintained by <b>pg_receivewal</b> and <b>pg_backupcluster</b>. It is put into PostgreSQL's <b>restore_command</b> by <b>pg_restorecluster</b>.</p> <h2>SEE ALSO</h2>
<p><b>pg_restorecluster</b>(1), <b>pg_backupcluster</b>(1).</p> <h2>AUTHOR</h2>
<p>Christoph Berg &lt;myon@debian.org&gt;</p>
