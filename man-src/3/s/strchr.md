---
title: "strchr(3)"
name: "strchr"
section: "3"
letter: "s"
url: "/docs/linux/man/3-strchr/"
description: "strchr – string search character"
---

<p>strchr – string search character</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;string.h&gt;
char *strchr(const char *s, int c);</code></pre><h2>DESCRIPTION</h2>
<p><b>strchr</b>() returns a pointer to the first occurrence of the character <i>c</i> in the string <i>s</i>.</p>
<p>It is equivalent to both of the following expressions:</p>

<pre>memchr(s, c, strlen(s) + 1)
strpbrk(s, (char [2]){c, '\0'})
</pre><h2>RETURN VALUE</h2>
<p><b>strchr</b>() returns a pointer to the matched character or NULL if the character is not found.</p>
<p>The terminating null byte is considered part of the string, so that if <i>c</i> is specified as '\0', <b>strchr</b>() returns a pointer to the terminator.</p> <h2>ATTRIBUTES</h2>
<p>For an explanation of the terms used in this section, see <b><a href="/docs/linux/man/7-attributes/">attributes</a></b>(7).</p>
<table border="1" style="border-style: solid;"> <tr> <td><b>Interface</b></td> <td><b>Attribute</b></td> <td><b>Value</b></td> </tr> <tr> <td>strchr ()</td> <td>Thread safety</td> <td>MT-Safe</td> </tr>
</table> <h2>STANDARDS</h2>
<p>C11, POSIX.1-2008.</p> <h2>HISTORY</h2>
<p>POSIX.1-2001, C89, SVr4, 4.3BSD.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-memchr/">memchr</a></b>(3), <b><a href="/docs/linux/man/3-string/">string</a></b>(3), <b><a href="/docs/linux/man/3-strchrnul/">strchrnul</a></b>(3), <b>strnul</b>(3), <b><a href="/docs/linux/man/3-strpbrk/">strpbrk</a></b>(3), <b><a href="/docs/linux/man/3-strrchr/">strrchr</a></b>(3), <b><a href="/docs/linux/man/3-strsep/">strsep</a></b>(3), <b><a href="/docs/linux/man/3-strspn/">strspn</a></b>(3), <b><a href="/docs/linux/man/3-strstr/">strstr</a></b>(3), <b><a href="/docs/linux/man/3-wcschr/">wcschr</a></b>(3),</p>
