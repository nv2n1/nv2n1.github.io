---

title: "rawmemchr(3)"
name: "rawmemchr"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rawmemchr/"
description: "rawmemchr – memory raw search character"
---

<p>rawmemchr – memory raw search character</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#define _GNU_SOURCE  /* See feature_test_macros(7) */
#include &lt;string.h&gt;
[[deprecated]] void *rawmemchr(const void *s, int c);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>rawmemchr</b>() function is similar to <b>memchr</b>(), but it assumes (i.e., the programmer knows for certain) that an instance of <i>c</i> lies somewhere in the memory area starting at the location pointed to by <i>s</i>.</p>
<p>If an instance of <i>c</i> is not found, the behavior is undefined. Use either <b><a href="/docs/linux/man/3-strlen/">strlen</a></b>(3) or <b><a href="/docs/linux/man/3-memchr/">memchr</a></b>(3) instead.</p> <h2>RETURN VALUE</h2>
<p>The <b>rawmemchr</b>() function returns a pointer to the matching byte.</p> <h2>ATTRIBUTES</h2>
<p>For an explanation of the terms used in this section, see <b><a href="/docs/linux/man/7-attributes/">attributes</a></b>(7).</p>
<table border="1" style="border-style: solid;"> <tr> <td><b>Interface</b></td> <td><b>Attribute</b></td> <td><b>Value</b></td> </tr> <tr> <td>rawmemchr ()</td> <td>Thread safety</td> <td>MT-Safe</td> </tr>
</table> <h2>STANDARDS</h2>
<p>GNU.</p> <h2>HISTORY</h2>
<p>glibc 2.1.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-memchr/">memchr</a></b>(3), <b><a href="/docs/linux/man/3-strlen/">strlen</a></b>(3), <b>strnul</b>(3)</p>
