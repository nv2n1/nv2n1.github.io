---

title: "memmove(3)"
name: "memmove"
section: "3"
letter: "m"
url: "/docs/linux/man/3-memmove/"
description: "memmove – memory move"
---

<p>memmove – memory move</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;string.h&gt;  // see memory.h(3head)
void *memmove(size_t n;
              void dest[n], const void src[n], size_t n);</code></pre><h2>DESCRIPTION</h2>
<p>This function is similar to <b><a href="/docs/linux/man/3-memcpy/">memcpy</a></b>(3), but the memory areas may overlap.</p> <h2>RETURN VALUE</h2>
<p>See <b><a href="/docs/linux/man/3-memcpy/">memcpy</a></b>(3).</p> <h2>ATTRIBUTES</h2>
<p>For an explanation of the terms used in this section, see <b><a href="/docs/linux/man/7-attributes/">attributes</a></b>(7).</p>
<table border="1" style="border-style: solid;"> <tr> <td><b>Interface</b></td> <td><b>Attribute</b></td> <td><b>Value</b></td> </tr> <tr> <td>memmove ()</td> <td>Thread safety</td> <td>MT-Safe</td> </tr>
</table> <h2>STANDARDS</h2>
<p>C11, POSIX.1-2008.</p> <h2>HISTORY</h2>
<p>POSIX.1-2001, C89, SVr4, 4.3BSD.</p> <h2>SEE ALSO</h2>
<p><b>memory.h</b>(3head), <b><a href="/docs/linux/man/3-memcpy/">memcpy</a></b>(3), <b><a href="/docs/linux/man/3-wmemmove/">wmemmove</a></b>(3)</p>
