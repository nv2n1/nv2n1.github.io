---
title: "memfill(3)"
name: "memfill"
section: "3"
letter: "m"
url: "/docs/linux/man/3-memfill/"
description: "memfill – fill memory area with pattern"
---

<p>memfill – fill memory area with pattern</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;publib.h&gt;
void *memfill(void *buf, size_t size, const void *pat, size_t patsize);</code></pre><h2>DESCRIPTION</h2>
<p><i>memfill</i> copies consecutive bytes from the pattern <i>pat</i> to consecutive bytes in the memory area <i>buf</i>, wrapping around in <i>pat</i> when its end is reached. <i>patsize</i> is the size of the pattern, <i>size</i> is the size of the memory area. The pattern and the memory area must not be overlapping.</p> <h2>RETURN VALUE</h2>
<p><i>memfill</i> returns its first argument.</p> <h2>EXAMPLE</h2>
<p>To initialize an integer array one might do the following.</p>

<pre>int temp, array[1024];
temp = 1234;
memfill(array, sizeof(array), &amp;temp, sizeof(temp));
</pre> <h2>SEE ALSO</h2>
<p>publib(3)</p> <h2>AUTHOR</h2>
<p>Lars Wirzenius (lars.wirzenius@helsinki.fi)</p>
