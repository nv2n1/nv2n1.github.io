---

title: "memchr(3)"
name: "memchr"
section: "3"
letter: "m"
url: "/docs/linux/man/3-memchr/"
description: "memchr – memory search character"
---

<p>memchr – memory search character</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;string.h&gt;  // see memory.h(3head)
void *memchr(size_t n;
             const void s[n], int c, size_t n);</code></pre><h2>DESCRIPTION</h2>
<p><b>memchr</b>() scans the initial <i>n</i> bytes of the memory area pointed to by <i>s</i> for the first instance of <i>c</i>.</p>
<p>Both <i>c</i> and the bytes of the memory area pointed to by <i>s</i> are interpreted as <i>unsigned char</i>.</p> <h2>RETURN VALUE</h2>
<p><b>memchr</b>() returns a pointer to the matching byte or NULL if the character does not occur in the given memory area.</p> <h2>ATTRIBUTES</h2>
<p>For an explanation of the terms used in this section, see <b><a href="/docs/linux/man/7-attributes/">attributes</a></b>(7).</p>
<table border="1" style="border-style: solid;"> <tr> <td><b>Interface</b></td> <td><b>Attribute</b></td> <td><b>Value</b></td> </tr> <tr> <td>memchr ()</td> <td>Thread safety</td> <td>MT-Safe</td> </tr>
</table> <h2>STANDARDS</h2>
<p>C11, POSIX.1-2008.</p> <h2>HISTORY</h2>
<p>POSIX.1-2001, C89, SVr4, 4.3BSD.</p> <h2>SEE ALSO</h2>
<p><b>memory.h</b>(3head), <b><a href="/docs/linux/man/3-memrchr/">memrchr</a></b>(3), <b><a href="/docs/linux/man/3-wmemchr/">wmemchr</a></b>(3)</p>
