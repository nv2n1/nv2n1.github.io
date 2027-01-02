---
title: "skk2cdb(1)"
name: "skk2cdb"
section: "1"
letter: "s"
url: "/docs/linux/man/1-skk2cdb/"
description: "skk2cdb – convert SKK dictionary file to cdb"
---

<p>skk2cdb – convert SKK dictionary file to cdb</p> <h2>SYNOPSIS</h2>
<pre><code>skk2cdb [SKK-JISYO [SKK-JISYO-CDB]]</code></pre><h2>DESCRIPTION</h2>
<p>skk2cdb converts SKK dictionary plain text file to cdb (DJB's constant database) from standard input (or SKK-JISYO) to standard output (or SKK-JISYO-CDB).</p>
<p>This command requires tinycdb's `cdb' command.</p> <h2>EXAMPLES</h2> <h3>Convert SKK-JISYO.foobar to SKK-JISYO.foobar.cdb</h3>
<pre>skk2cdb &lt; SKK-JISYO.foobar &gt; SKK-JISYO.foobar.cdb
or
skk2cdb SKK-JISYO.foobar SKK-JISYO.foobar.cdb</pre> <h2>BUGS</h2>
<p>This command is provided by Debian. It is not integrated in the upstream source.</p>
