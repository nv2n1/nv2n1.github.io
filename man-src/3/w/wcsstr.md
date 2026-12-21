---
title: "wcsstr(3)"
name: "wcsstr"
section: "3"
letter: "w"
url: "/docs/linux/man/3-wcsstr/"
description: "wcsstr – locate a substring in a wide-character string"
---

<p>wcsstr – locate a substring in a wide-character string</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;wchar.h&gt;
wchar_t *wcsstr(const wchar_t *haystack, const wchar_t *needle);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>wcsstr</b>() function is the wide-character equivalent of the <b><a href="/docs/linux/man/3-strstr/">strstr</a></b>(3) function. It searches for the first occurrence of the wide-character string <i>needle</i> (without its terminating null wide character (L'\0')) as a substring in the wide-character string <i>haystack</i>.</p> <h2>RETURN VALUE</h2>
<p>The <b>wcsstr</b>() function returns a pointer to the first occurrence of <i>needle</i> in <i>haystack</i>. It returns NULL if <i>needle</i> does not occur as a substring in <i>haystack</i>.</p>
<p>Note the special case: If <i>needle</i> is the empty wide-character string, the return value is always <i>haystack</i> itself.</p> <h2>ATTRIBUTES</h2>
<p>For an explanation of the terms used in this section, see <b><a href="/docs/linux/man/7-attributes/">attributes</a></b>(7).</p>
<table border="1" style="border-style: solid;"> <tr> <td><b>Interface</b></td> <td><b>Attribute</b></td> <td><b>Value</b></td> </tr> <tr> <td>wcsstr ()</td> <td>Thread safety</td> <td>MT-Safe</td> </tr>
</table> <h2>STANDARDS</h2>
<p>C11, POSIX.1-2008.</p> <h2>HISTORY</h2>
<p>POSIX.1-2001, C99.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-strstr/">strstr</a></b>(3), <b><a href="/docs/linux/man/3-wcschr/">wcschr</a></b>(3)</p>
