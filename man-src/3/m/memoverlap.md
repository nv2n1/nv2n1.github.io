---
title: "memoverlap(3)"
name: "memoverlap"
section: "3"
letter: "m"
url: "/docs/linux/man/3-memoverlap/"
description: "memoverlap – check whether two memory blocks overlap"
---

<p>memoverlap – check whether two memory blocks overlap</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;publib.h&gt;
int memoverlap(const void *t, size_t ts, const void *s, size_t ss);</code></pre><h2>DESCRIPTION</h2>
<p><i>memoverlap</i> checks whether the memory blocks <i>t</i>--(<i>t+ts-1</i>) and <i>s</i>--(<i>s+ss-1</i>) overlap. Neither pointer argument may be NULL, but the sizes may be 0. The memory blocks can be arbitrary, they do not have to be part of the same array. Therefore, this function hides the unportable pointer comparison that one would otherwise rely on.</p> <h2>RETURN VALUE</h2>
<p><i>memoverlap</i> returns 0 if the blocks do not overlap, and nonzero if they do.</p> <h2>SEE ALSO</h2>
<p>publib(3)</p> <h2>AUTHOR</h2>
<p>Lars Wirzenius (lars.wirzenius@helsinki.fi)</p>
