---
title: "wcschr(3)"
name: "wcschr"
section: "3"
letter: "w"
url: "/docs/linux/man/3-wcschr/"
description: "wcschr – search a wide character in a wide-character string"
---

<p>wcschr – search a wide character in a wide-character string</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;wchar.h&gt;
wchar_t *wcschr(const wchar_t *wcs, wchar_t wc);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>wcschr</b>() function is the wide-character equivalent of the <b><a href="/docs/linux/man/3-strchr/">strchr</a></b>(3) function. It searches the first occurrence of <i>wc</i> in the wide-character string pointed to by <i>wcs</i>.</p> <h2>RETURN VALUE</h2>
<p>The <b>wcschr</b>() function returns a pointer to the first occurrence of <i>wc</i> in the wide-character string pointed to by <i>wcs</i>, or NULL if <i>wc</i> does not occur in the string.</p> <h2>ATTRIBUTES</h2>
<p>For an explanation of the terms used in this section, see <b><a href="/docs/linux/man/7-attributes/">attributes</a></b>(7).</p>
<table border="1" style="border-style: solid;"> <tr> <td><b>Interface</b></td> <td><b>Attribute</b></td> <td><b>Value</b></td> </tr> <tr> <td>wcschr ()</td> <td>Thread safety</td> <td>MT-Safe</td> </tr>
</table> <h2>STANDARDS</h2>
<p>C11, POSIX.1-2008.</p> <h2>HISTORY</h2>
<p>POSIX.1-2001, C99.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-strchr/">strchr</a></b>(3), <b><a href="/docs/linux/man/3-wcspbrk/">wcspbrk</a></b>(3), <b><a href="/docs/linux/man/3-wcsrchr/">wcsrchr</a></b>(3), <b><a href="/docs/linux/man/3-wcsstr/">wcsstr</a></b>(3), <b><a href="/docs/linux/man/3-wmemchr/">wmemchr</a></b>(3)</p>
