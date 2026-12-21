---
title: "wcswidth(3)"
name: "wcswidth"
section: "3"
letter: "w"
url: "/docs/linux/man/3-wcswidth/"
description: "wcswidth – determine columns needed for a fixed-size wide-character string"
---

<p>wcswidth – determine columns needed for a fixed-size wide-character string</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#define _XOPEN_SOURCE             /* See feature_test_macros(7) */
#include &lt;wchar.h&gt;
int wcswidth(const wchar_t *s, size_t n);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>wcswidth</b>() function returns the number of columns needed to represent the wide-character string pointed to by <i>s</i>, but at most <i>n</i> wide characters. If a nonprintable wide character occurs among these characters, -1 is returned.</p> <h2>RETURN VALUE</h2>
<p>The <b>wcswidth</b>() function returns the number of column positions for the wide-character string <i>s</i>, truncated to at most length <i>n</i>.</p> <h2>ATTRIBUTES</h2>
<p>For an explanation of the terms used in this section, see <b><a href="/docs/linux/man/7-attributes/">attributes</a></b>(7).</p>
<table border="1" style="border-style: solid;"> <tr> <td><b>Interface</b></td> <td><b>Attribute</b></td> <td><b>Value</b></td> </tr> <tr> <td>wcswidth ()</td> <td>Thread safety</td> <td>MT-Safe locale</td> </tr>
</table> <h2>STANDARDS</h2>
<p>POSIX.1-2008.</p> <h2>HISTORY</h2>
<p>POSIX.1-2001.</p> <h2>NOTES</h2>
<p>The behavior of <b>wcswidth</b>() depends on the <b>LC_CTYPE</b> category of the current locale.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-iswprint/">iswprint</a></b>(3), <b><a href="/docs/linux/man/3-wcwidth/">wcwidth</a></b>(3)</p>
