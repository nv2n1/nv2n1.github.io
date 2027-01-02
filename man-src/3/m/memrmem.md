---
title: "memrmem(3)"
name: "memrmem"
section: "3"
letter: "m"
url: "/docs/linux/man/3-memrmem/"
description: "memrmem – find last occurrence of memory block within another memory block"
---

<p>memrmem – find last occurrence of memory block within another memory block</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;publib.h&gt;
void *memrmem(const void *v, size_t size,
                const void *pat, size_t patsize);</code></pre><h2>DESCRIPTION</h2>
<p><i>memrmem</i> finds the last occurrence of memory block <i>pat</i> within memory block <i>v</i>.</p> <h2>RETURN VALUE</h2>
<p><i>memrmem</i> returns a pointer to the first byte of the match, if it finds any, or a null pointer if there are no matches.</p> <h2>SEE ALSO</h2>
<p>publib(3), <a href="/docs/linux/man/3-memmem/">memmem</a>(3), <a href="/docs/linux/man/3-strstr/">strstr</a>(3), strrstr(3)</p> <h2>AUTHOR</h2>
<p>Lars Wirzenius (lars.wirzenius@helsinki.fi)</p>
