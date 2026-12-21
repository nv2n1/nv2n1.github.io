---
title: "wcslen(3)"
name: "wcslen"
section: "3"
letter: "w"
url: "/docs/linux/man/3-wcslen/"
description: "wcslen – determine the length of a wide-character string"
---

<p>wcslen – determine the length of a wide-character string</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;wchar.h&gt;
size_t wcslen(const wchar_t *s);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>wcslen</b>() function is the wide-character equivalent of the <b><a href="/docs/linux/man/3-strlen/">strlen</a></b>(3) function. It determines the length of the wide-character string pointed to by <i>s</i>, excluding the terminating null wide character (L'\0').</p> <h2>RETURN VALUE</h2>
<p>The <b>wcslen</b>() function returns the number of wide characters in <i>s</i>.</p> <h2>ATTRIBUTES</h2>
<p>For an explanation of the terms used in this section, see <b><a href="/docs/linux/man/7-attributes/">attributes</a></b>(7).</p>
<table border="1" style="border-style: solid;"> <tr> <td><b>Interface</b></td> <td><b>Attribute</b></td> <td><b>Value</b></td> </tr> <tr> <td>wcslen ()</td> <td>Thread safety</td> <td>MT-Safe</td> </tr>
</table> <h2>STANDARDS</h2>
<p>C11, POSIX.1-2008.</p> <h2>HISTORY</h2>
<p>POSIX.1-2001, C99.</p> <h2>NOTES</h2>
<p>In cases where the input buffer may not contain a terminating null wide character, <b><a href="/docs/linux/man/3-wcsnlen/">wcsnlen</a></b>(3) should be used instead.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-strlen/">strlen</a></b>(3)</p>
