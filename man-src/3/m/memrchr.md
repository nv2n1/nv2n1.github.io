---

title: "memrchr(3)"
name: "memrchr"
section: "3"
letter: "m"
url: "/docs/linux/man/3-memrchr/"
description: "memrchr – memory rear-search character"
---

<p>memrchr – memory rear-search character</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#define _GNU_SOURCE  // See feature_test_macros(7)
#include &lt;string.h&gt;  // see memory.h(3head)
void *memrchr(size_t n;
              const void s[n], int c, size_t n);</code></pre><h2>DESCRIPTION</h2>
<p><b>memrchr</b>() is like <b><a href="/docs/linux/man/3-memchr/">memchr</a></b>(3), except that it searches backward from the end of the <i>n</i> bytes pointed to by <i>s</i> instead of forward from the beginning.</p> <h2>RETURN VALUE</h2>
<p>See <b><a href="/docs/linux/man/3-memchr/">memchr</a></b>(3).</p> <h2>ATTRIBUTES</h2>
<p>For an explanation of the terms used in this section, see <b><a href="/docs/linux/man/7-attributes/">attributes</a></b>(7).</p>
<table border="1" style="border-style: solid;"> <tr> <td><b>Interface</b></td> <td><b>Attribute</b></td> <td><b>Value</b></td> </tr> <tr> <td>memrchr ()</td> <td>Thread safety</td> <td>MT-Safe</td> </tr>
</table> <h2>STANDARDS</h2>
<p>GNU.</p> <h2>HISTORY</h2>
<p>glibc 2.2.</p> <h2>SEE ALSO</h2>
<p><b>memory.h</b>(3head), <b><a href="/docs/linux/man/3-memchr/">memchr</a></b>(3)</p>
