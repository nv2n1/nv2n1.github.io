---
title: "wmemchr(3)"
name: "wmemchr"
section: "3"
letter: "w"
url: "/docs/linux/man/3-wmemchr/"
description: "wmemchr – search a wide character in a wide-character array"
---

<p>wmemchr – search a wide character in a wide-character array</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;wchar.h&gt;
wchar_t *wmemchr(size_t n;
                 const wchar_t s[n], wchar_t c, size_t n);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>wmemchr</b>() function is the wide-character equivalent of the <b><a href="/docs/linux/man/3-memchr/">memchr</a></b>(3) function. It searches the <i>n</i> wide characters starting at <i>s</i> for the first occurrence of the wide character <i>c</i>.</p> <h2>RETURN VALUE</h2>
<p>The <b>wmemchr</b>() function returns a pointer to the first occurrence of <i>c</i> among the <i>n</i> wide characters starting at <i>s</i>, or NULL if <i>c</i> does not occur among these.</p> <h2>ATTRIBUTES</h2>
<p>For an explanation of the terms used in this section, see <b><a href="/docs/linux/man/7-attributes/">attributes</a></b>(7).</p>
<table border="1" style="border-style: solid;"> <tr> <td><b>Interface</b></td> <td><b>Attribute</b></td> <td><b>Value</b></td> </tr> <tr> <td>wmemchr ()</td> <td>Thread safety</td> <td>MT-Safe</td> </tr>
</table> <h2>STANDARDS</h2>
<p>C11, POSIX.1-2008.</p> <h2>HISTORY</h2>
<p>POSIX.1-2001, C99.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-memchr/">memchr</a></b>(3), <b><a href="/docs/linux/man/3-wcschr/">wcschr</a></b>(3)</p>
