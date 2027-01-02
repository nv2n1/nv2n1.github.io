---
title: "memarrfill(3)"
name: "memarrfill"
section: "3"
letter: "m"
url: "/docs/linux/man/3-memarrfill/"
description: "memarrfill – fill an array with the value of its first element"
---

<p>memarrfill – fill an array with the value of its first element</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;publib.h&gt;
void *memarrfill(void *arr, size_t elsize, size_t nelem);</code></pre><h2>DESCRIPTION</h2>
<p><i>memarrfill</i> sets all elements the array <i>arr</i> to the value of its first element. The array has <i>nelem</i> elements (including the first one), each of which is <i>elsize</i> bytes big.</p> <h2>RETURN VALUE</h2>
<p><i>memarrfill</i> returns its first argument.</p> <h2>SEE ALSO</h2>
<p>publib(3), memfill(3)</p> <h2>AUTHOR</h2>
<p>Lars Wirzenius (lars.wirzenius@helsinki.fi)</p>
