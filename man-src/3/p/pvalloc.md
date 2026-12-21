---
title: "pvalloc(3)"
name: "pvalloc"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pvalloc/"
description: "pvalloc – page-sized page-aligned memory allocation"
---

<p>pvalloc – page-sized page-aligned memory allocation</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;malloc.h&gt;
[[deprecated]] void *pvalloc(size_t size);</code></pre><h2>DESCRIPTION</h2>
<p><b>pvalloc</b>() is similar to <b>valloc</b>(), but rounds the size of the allocation up to the next multiple of the system page size.</p> <h2>ATTRIBUTES</h2>
<p>For an explanation of the terms used in this section, see <b><a href="/docs/linux/man/7-attributes/">attributes</a></b>(7).</p>
<table border="1" style="border-style: solid;"> <tr> <td><b>Interface</b></td> <td><b>Attribute</b></td> <td><b>Value</b></td> </tr> <tr> <td>pvalloc ()</td> <td>Thread safety</td> <td>MT-Unsafe init</td> </tr>
</table> <h2>STANDARDS</h2>
<p>GNU.</p> <h2>HISTORY</h2>
<p>glibc 2.0.</p> <h2>CAVEATS</h2>
<p>See <b><a href="/docs/linux/man/3-valloc/">valloc</a></b>(3).</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-valloc/">valloc</a></b>(3)</p>
