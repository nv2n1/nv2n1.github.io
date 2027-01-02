---
title: "memisort(3)"
name: "memisort"
section: "3"
letter: "m"
url: "/docs/linux/man/3-memisort/"
description: "memisort – insert new element into sorted array"
---

<p>memisort – insert new element into sorted array</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;publib.h&gt;
void memisort(void *base, size_t nelem, size_t elsize, const void *new,
		int (*comp)(const void *, const void *));</code></pre><h2>DESCRIPTION</h2>
<p><i>memisort</i> inserts a new element into a sorted array, in the proper place to keep the array sorted. <i>base</i>, <i>elsize</i>, <i>nelem</i>, and <i>comp</i> are as for <i><a href="/docs/linux/man/3-qsort/">qsort</a></i>(3), <i>new</i> is a pointer to the new element.</p> <h2>SEE ALSO</h2>
<p>publib(3), <a href="/docs/linux/man/3-qsort/">qsort</a>(3)</p> <h2>AUTHOR</h2>
<p>Lars Wirzenius (lars.wirzenius@helsinki.fi)</p>
