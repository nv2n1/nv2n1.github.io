---
title: "tdb(3)"
name: "tdb"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tdb/"
description: "tdb – trivial database"
---

<p>tdb – trivial database</p> <h2>SYNOPSIS</h2>
<pre><code>A database similar to gdbm which allows multiple simultaneous writers.</code></pre><h2>DESCRIPTION</h2>
<p>This is a simple database API. It was inspired by the realisation that in Samba we have several ad-hoc bits of code that essentially implement small databases for sharing structures between parts of Samba. As I was about to add another I realised that a generic database module was called for to replace all the ad-hoc bits.</p>
<p>I based the interface on gdbm. I couldn't use gdbm as we need to be able to have multiple writers to the databases at one time.</p> <h2>AUTHORS</h2>
<p>Software: Andrew Tridgell &lt;tridge@linuxcare.com&gt; and Luke Kenneth Casson Leighton Man page: Ben Woodard &lt;ben@valinux.com&gt;</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-gdbm/">gdbm</a></b>(3), <b>tdb_open</b>(3), <b>tdb_close</b>(3), <b>tdb_delete</b>(3), <b>tdb_error</b>(3), <b>tdb_exists</b>(3), <b>tdb_fetch</b>(3), <b>tdb_firstkey</b>(3), <b>tdb_store</b>(3), <b>tdb_traverse</b>(3), <b>tdb_lockall</b>(3), <b>tdb_lockkeys</b>(3), <b>tdb_chainlock</b>(3)</p>
