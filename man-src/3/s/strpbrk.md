---
title: "strpbrk(3)"
name: "strpbrk"
section: "3"
letter: "s"
url: "/docs/linux/man/3-strpbrk/"
description: "strpbrk – string search characters"
---

<p>strpbrk – string search characters</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;string.h&gt;
char *strpbrk(const char *s, const char *accept);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>strpbrk</b>() function locates the first occurrence in the string <i>s</i> of any of the bytes in the string <i>accept</i>.</p> <h2>RETURN VALUE</h2>
<p>The <b>strpbrk</b>() function returns a pointer to the byte in <i>s</i> that matches one of the bytes in <i>accept</i>, or NULL if no such byte is found.</p> <h2>ATTRIBUTES</h2>
<p>For an explanation of the terms used in this section, see <b><a href="/docs/linux/man/7-attributes/">attributes</a></b>(7).</p>
<table border="1" style="border-style: solid;"> <tr> <td><b>Interface</b></td> <td><b>Attribute</b></td> <td><b>Value</b></td> </tr> <tr> <td>strpbrk ()</td> <td>Thread safety</td> <td>MT-Safe</td> </tr>
</table> <h2>STANDARDS</h2>
<p>C11, POSIX.1-2008.</p> <h2>HISTORY</h2>
<p>POSIX.1-2001, C89, SVr4, 4.3BSD.</p> <h2>BUGS</h2>
<p>The name of this function is bad. It should have been named strchrs(). The NAME section above reflects this.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-strchr/">strchr</a></b>(3), <b><a href="/docs/linux/man/3-string/">string</a></b>(3), <b><a href="/docs/linux/man/3-strsep/">strsep</a></b>(3), <b><a href="/docs/linux/man/3-strspn/">strspn</a></b>(3), <b><a href="/docs/linux/man/3-strstr/">strstr</a></b>(3), <b><a href="/docs/linux/man/3-wcspbrk/">wcspbrk</a></b>(3)</p>
