---

title: "memmem(3)"
name: "memmem"
section: "3"
letter: "m"
url: "/docs/linux/man/3-memmem/"
description: "memmem – memory search submemory"
---

<p>memmem – memory search submemory</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#define _GNU_SOURCE         /* See feature_test_macros(7) */
#include &lt;string.h&gt;  // see memory.h(3head)
void *memmem(size_t hsize, size_t nsize;
             const void haystack[hsize], size_t hsize,
             const void needle[nsize], size_t nsize);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>memmem</b>() function finds the start of the first occurrence of the substring <i>needle</i> of size <i>nsize</i> in the memory area <i>haystack</i> of size <i>hsize</i>.</p> <h2>RETURN VALUE</h2>
<p>The <b>memmem</b>() function returns a pointer to the beginning of the substring, or NULL if the substring is not found.</p> <h2>ATTRIBUTES</h2>
<p>For an explanation of the terms used in this section, see <b><a href="/docs/linux/man/7-attributes/">attributes</a></b>(7).</p>
<table border="1" style="border-style: solid;"> <tr> <td><b>Interface</b></td> <td><b>Attribute</b></td> <td><b>Value</b></td> </tr> <tr> <td>memmem ()</td> <td>Thread safety</td> <td>MT-Safe</td> </tr>
</table> <h2>STANDARDS</h2>
<p>None.</p> <h2>HISTORY</h2>
<p>musl libc 0.9.7; FreeBSD 6.0, OpenBSD 5.4, NetBSD, Illumos.</p> <h2>BUGS</h2>
<p>In glibc 2.0, if <i>needle</i> is empty, <b>memmem</b>() returns a pointer to the last byte of <i>haystack</i>. This is fixed in glibc 2.1.</p> <h2>SEE ALSO</h2>
<p><b>memory.h</b>(3head)</p>
