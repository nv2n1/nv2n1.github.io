---
title: "wcsspn(3)"
name: "wcsspn"
section: "3"
letter: "w"
url: "/docs/linux/man/3-wcsspn/"
description: "wcsspn – get length of a prefix wide-character substring"
---

<p>wcsspn – get length of a prefix wide-character substring</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;wchar.h&gt;
size_t wcsspn(const wchar_t *wcs, const wchar_t *accept);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>wcsspn</b>() function is the wide-character equivalent of the <b><a href="/docs/linux/man/3-strspn/">strspn</a></b>(3) function. It determines the length of the longest initial segment of <i>wcs</i> which consists entirely of wide-characters listed in <i>accept</i>. In other words, it searches for the first occurrence in the wide-character string <i>wcs</i> of a wide-character not contained in the wide-character string <i>accept</i>.</p> <h2>RETURN VALUE</h2>
<p>The <b>wcsspn</b>() function returns the number of wide characters in the longest initial segment of <i>wcs</i> which consists entirely of wide-characters listed in <i>accept</i>. In other words, it returns the position of the first occurrence in the wide-character string <i>wcs</i> of a wide-character not contained in the wide-character string <i>accept</i>, or <i>wcslen(wcs)</i> if there is none.</p> <h2>ATTRIBUTES</h2>
<p>For an explanation of the terms used in this section, see <b><a href="/docs/linux/man/7-attributes/">attributes</a></b>(7).</p>
<table border="1" style="border-style: solid;"> <tr> <td><b>Interface</b></td> <td><b>Attribute</b></td> <td><b>Value</b></td> </tr> <tr> <td>wcsspn ()</td> <td>Thread safety</td> <td>MT-Safe</td> </tr>
</table> <h2>STANDARDS</h2>
<p>C11, POSIX.1-2008.</p> <h2>HISTORY</h2>
<p>POSIX.1-2001, C99.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-strspn/">strspn</a></b>(3), <b><a href="/docs/linux/man/3-wcscspn/">wcscspn</a></b>(3)</p>
