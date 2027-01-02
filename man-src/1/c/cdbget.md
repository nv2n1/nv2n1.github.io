---
title: "cdbget(1)"
name: "cdbget"
section: "1"
letter: "c"
url: "/docs/linux/man/1-cdbget/"
description: "cdbget – search for a record in a constant database"
---

<p>cdbget – search for a record in a constant database</p> <h2>SYNOPSIS</h2>
<pre><code>cdbget key [ skip ]</code></pre><h2>DESCRIPTION</h2>
<p><b>cdbget</b> searches for a record with key <i>key</i> in a constant database. The constant database must be readable (and seekable) on <b>cdbget</b>'s standard input.</p>
<p>Normally <b>cdbget</b> prints the data in the first record with key <i>key</i> and exits 0. If there is no record with the key <i>key</i>, <b>cdbget</b> exits 100 without printing anything.</p>
<p>If <b>cdbget</b> encounters a read error, write error, or database format error, it complains and exits 111.</p>
<p>Given a numeric <i>skip</i> argument, <b>cdbget</b> skips past the first <i>skip</i> records with key <i>key</i>, and prints the data in the next record.</p> <h2>SEE ALSO</h2>
<p>cdbmake(1), cdbdump(1), cdbstats(1)</p>
