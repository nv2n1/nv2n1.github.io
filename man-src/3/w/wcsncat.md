---
title: "wcsncat(3)"
name: "wcsncat"
section: "3"
letter: "w"
url: "/docs/linux/man/3-wcsncat/"
description: "wcsncat – concatenate two wide-character strings"
---

<p>wcsncat – concatenate two wide-character strings</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;wchar.h&gt;
wchar_t *wcsncat(size_t n;
                 wchar_t *restrict dest,
                 const wchar_t src[restrict n],
                 size_t n);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>wcsncat</b>() function is the wide-character equivalent of the <b><a href="/docs/linux/man/3-strncat/">strncat</a></b>(3) function. It copies at most <i>n</i> wide characters from the wide-character string pointed to by <i>src</i> to the end of the wide-character string pointed to by <i>dest</i>, and adds a terminating null wide character (L'\0').</p>
<p>The strings may not overlap.</p>
<p>The programmer must ensure that there is room for at least <i>wcslen(dest)</i>+<i>n</i>+1 wide characters at <i>dest</i>.</p> <h2>RETURN VALUE</h2>
<p><b>wcsncat</b>() returns <i>dest</i>.</p> <h2>ATTRIBUTES</h2>
<p>For an explanation of the terms used in this section, see <b><a href="/docs/linux/man/7-attributes/">attributes</a></b>(7).</p>
<table border="1" style="border-style: solid;"> <tr> <td><b>Interface</b></td> <td><b>Attribute</b></td> <td><b>Value</b></td> </tr> <tr> <td>wcsncat ()</td> <td>Thread safety</td> <td>MT-Safe</td> </tr>
</table> <h2>STANDARDS</h2>
<p>C11, POSIX.1-2008.</p> <h2>HISTORY</h2>
<p>POSIX.1-2001, C99.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-strncat/">strncat</a></b>(3), <b><a href="/docs/linux/man/3-wcscat/">wcscat</a></b>(3)</p>
