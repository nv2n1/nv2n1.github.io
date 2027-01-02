---
title: "memdel(3)"
name: "memdel"
section: "3"
letter: "m"
url: "/docs/linux/man/3-memdel/"
description: "memdel – remove bytes from beginning of memory block"
---

<p>memdel – remove bytes from beginning of memory block</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;publib.h&gt;
void *memdel(void *p, size_t size, size_t n);</code></pre><h2>DESCRIPTION</h2>
<p><i>memdel</i> moves the contents of the block pointed to by <i>p</i> towards the beginning, <i>n</i> steps. The values of the last <i>n</i> bytes of the block are indeterminate.</p>
<p><i>p</i> must not be a null pointer. <i>size</i> and <i>n</i> may be zero.</p> <h2>RETURN VALUE</h2>
<p><i>memdel</i> returns its first argument.</p> <h2>SEE ALSO</h2>
<p>publib(3), strdel(3)</p> <h2>AUTHOR</h2>
<p>Lars Wirzenius (lars.wirzenius@helsinki.fi)</p>
