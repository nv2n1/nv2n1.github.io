---
title: "wcspbrk(3)"
name: "wcspbrk"
section: "3"
letter: "w"
url: "/docs/linux/man/3-wcspbrk/"
description: "wcspbrk – search a wide-character string for any of a set of wide characters"
---

<p>wcspbrk – search a wide-character string for any of a set of wide characters</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;wchar.h&gt;
wchar_t *wcspbrk(const wchar_t *wcs, const wchar_t *accept);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>wcspbrk</b>() function is the wide-character equivalent of the <b><a href="/docs/linux/man/3-strpbrk/">strpbrk</a></b>(3) function. It searches for the first occurrence in the wide-character string pointed to by <i>wcs</i> of any of the characters in the wide-character string pointed to by <i>accept</i>.</p> <h2>RETURN VALUE</h2>
<p>The <b>wcspbrk</b>() function returns a pointer to the first occurrence in <i>wcs</i> of any of the characters listed in <i>accept</i>. If <i>wcs</i> contains none of these characters, NULL is returned.</p> <h2>ATTRIBUTES</h2>
<p>For an explanation of the terms used in this section, see <b><a href="/docs/linux/man/7-attributes/">attributes</a></b>(7).</p>
<table border="1" style="border-style: solid;"> <tr> <td><b>Interface</b></td> <td><b>Attribute</b></td> <td><b>Value</b></td> </tr> <tr> <td>wcspbrk ()</td> <td>Thread safety</td> <td>MT-Safe</td> </tr>
</table> <h2>STANDARDS</h2>
<p>C11, POSIX.1-2008.</p> <h2>HISTORY</h2>
<p>POSIX.1-2001, C99.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-strpbrk/">strpbrk</a></b>(3), <b><a href="/docs/linux/man/3-wcschr/">wcschr</a></b>(3), <b><a href="/docs/linux/man/3-wcscspn/">wcscspn</a></b>(3)</p>
