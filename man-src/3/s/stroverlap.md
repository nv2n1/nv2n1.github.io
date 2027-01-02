---
title: "stroverlap(3)"
name: "stroverlap"
section: "3"
letter: "s"
url: "/docs/linux/man/3-stroverlap/"
description: "stroverlap – check whether two strings overlap"
---

<p>stroverlap – check whether two strings overlap</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;publib.h&gt;
int stroverlap(const char *s, const char *t);</code></pre><h2>DESCRIPTION</h2>
<p><i>stroverlap</i> checks whether the storage used by two strings overlap (i.e., if they even partially stored in the same place in memory).</p> <h2>RETURN VALUE</h2>
<p><i>stroverlap</i> returns 0 for no overlap, nonzero for any overlap at all.</p> <h2>SEE ALSO</h2>
<p>publib(3), memoverlap(3)</p> <h2>AUTHOR</h2>
<p>Lars Wirzenius (lars.wirzenius@helsinki.fi)</p>
