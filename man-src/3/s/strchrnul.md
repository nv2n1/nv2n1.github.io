---
title: "strchrnul(3)"
name: "strchrnul"
section: "3"
letter: "s"
url: "/docs/linux/man/3-strchrnul/"
description: "strchrnul – string search character or NUL"
---

<p>strchrnul – string search character or NUL</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#define _GNU_SOURCE  /* See feature_test_macros(7) */
#include &lt;string.h&gt;
char *strchrnul(const char *s, int c);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>strchrnul</b>() function is like <b><a href="/docs/linux/man/3-strchr/">strchr</a></b>(3) except that if <i>c</i> is not found in <i>s</i>, then it returns a pointer to the null byte at the end of <i>s</i>.</p>
<p>It is equivalent to both of the following expressions:</p>

<pre>strchr(s, c) ?: strnul(s)
s + strcspn(s, (char [2]){c, '\0'})
</pre><h2>RETURN VALUE</h2>
<p>The <b>strchrnul</b>() function returns a pointer to the matched character, or a pointer to the null byte at the end of <i>s</i> if the character is not found.</p> <h2>ATTRIBUTES</h2>
<p>For an explanation of the terms used in this section, see <b><a href="/docs/linux/man/7-attributes/">attributes</a></b>(7).</p>
<table border="1" style="border-style: solid;"> <tr> <td><b>Interface</b></td> <td><b>Attribute</b></td> <td><b>Value</b></td> </tr> <tr> <td>strchrnul ()</td> <td>Thread safety</td> <td>MT-Safe</td> </tr>
</table> <h2>STANDARDS</h2>
<p>GNU.</p> <h2>HISTORY</h2>
<p>glibc 2.1.1, FreeBSD 10, NetBSD 8.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-string/">string</a></b>(3), <b><a href="/docs/linux/man/3-strchr/">strchr</a></b>(3), <b>strnul</b>(3), <b><a href="/docs/linux/man/3-strcspn/">strcspn</a></b>(3), <b><a href="/docs/linux/man/3-strspn/">strspn</a></b>(3)</p>
