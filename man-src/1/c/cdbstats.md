---
title: "cdbstats(1)"
name: "cdbstats"
section: "1"
letter: "c"
url: "/docs/linux/man/1-cdbstats/"
description: "cdbstats – print constant database statistics"
---

<p>cdbstats – print constant database statistics</p> <h2>SYNOPSIS</h2>
<pre><code>cdbstats</code></pre><h2>DESCRIPTION</h2>
<p><b>cdbstats</b> reads a (seekable) constant database from its standard input and prints a few statistics:</p>
<p> <br/> * records is the number of records in the database, <br/> * d0 is the number of records at distance 0 from their hash, <br/> * d1 is the number of records at distance 1 from their hash, etc.</p> <h2>SEE ALSO</h2>
<p>cdbmake(1), cdbget(1), cdbdump(1)</p>
