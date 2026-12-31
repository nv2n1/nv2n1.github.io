---
title: "amcheckdb(8)"
name: "amcheckdb"
section: "8"
letter: "a"
url: "/docs/linux/man/8-amcheckdb/"
description: "amcheckdb – check Amanda database for tape consistency"
---

<p>amcheckdb – check Amanda database for tape consistency</p> <h2>SYNOPSIS</h2>
<pre><code>amcheckdb config</code></pre><h2>DESCRIPTION</h2>
<p><b>Amcheckdb</b> verifies that every tape mentioned in the Amanda database is still valid in the <b><a href="/docs/linux/man/5-tapelist/">tapelist</a></b>(5).</p>
<p>See the <b><a href="/docs/linux/man/8-amanda/">amanda</a></b>(8) man page for more details about Amanda.</p> <h2>EXAMPLE</h2>
<p>This shows a normal response:</p>
<pre># amcheckdb daily
Ready.</pre>
<p>This shows tape <i>DMP014</i> is still listed in the database but is no longer listed in the <b><a href="/docs/linux/man/5-tapelist/">tapelist</a></b>(5):</p>
<pre># amcheckdb daily
Tape DMP014 missing in /usr/local/etc/amanda//daily/tapelist
Ready.</pre> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-amanda/">amanda</a></b>(8), <b><a href="/docs/linux/man/8-amadmin/">amadmin</a></b>(8), <b><a href="/docs/linux/man/8-amrmtape/">amrmtape</a></b>(8)</p>
<p>The Amanda Wiki: : http://wiki.zmanda.com/</p> <h2>AUTHORS</h2>
<p><b>Adrian T. Filipi-Martin</b> &lt;atf3r@cs.virginia.edu&gt;</p>
<p><b>Stefan G. Weichinger</b> &lt;sgw@amanda.org&gt;</p>
