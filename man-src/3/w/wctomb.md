---
title: "wctomb(3)"
name: "wctomb"
section: "3"
letter: "w"
url: "/docs/linux/man/3-wctomb/"
description: "wctomb – convert a wide character to a multibyte sequence"
---

<p>wctomb – convert a wide character to a multibyte sequence</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;stdlib.h&gt;
int wctomb(char *s, wchar_t wc);</code></pre><h2>DESCRIPTION</h2>
<p>If <i>s</i> is not NULL, the <b>wctomb</b>() function converts the wide character <i>wc</i> to its multibyte representation and stores it at the beginning of the character array pointed to by <i>s</i>. It updates the shift state, which is stored in a static anonymous variable known only to the <b>wctomb</b>() function, and returns the length of said multibyte representation, that is, the number of bytes written at <i>s</i>.</p>
<p>At most <b>MB_CUR_MAX</b> bytes will be written at <i>s</i>. The programmer must ensure that there is enough room to store the multibyte sequence at <i>s</i>.</p>
<p>If <i>s</i> is NULL, the <b>wctomb</b>() function resets the shift state, known only to this function, to the initial state, and returns nonzero if the encoding has nontrivial shift state, or zero if the encoding is stateless.</p> <h2>RETURN VALUE</h2>
<p>If <i>s</i> is not NULL, the <b>wctomb</b>() function returns the number of bytes that have been written to the byte array at <i>s</i>. If <i>wc</i> can not be represented as a multibyte sequence (according to the current locale), -1 is returned.</p>
<p>If <i>s</i> is NULL, the <b>wctomb</b>() function returns nonzero if the encoding has nontrivial shift state, or zero if the encoding is stateless.</p> <h2>ATTRIBUTES</h2>
<p>For an explanation of the terms used in this section, see <b><a href="/docs/linux/man/7-attributes/">attributes</a></b>(7).</p>
<table border="1" style="border-style: solid;"> <tr> <td><b>Interface</b></td> <td><b>Attribute</b></td> <td><b>Value</b></td> </tr> <tr> <td>wctomb ()</td> <td>Thread safety</td> <td>MT-Unsafe race</td> </tr>
</table> <h2>VERSIONS</h2>
<p>The function <b><a href="/docs/linux/man/3-wcrtomb/">wcrtomb</a></b>(3) provides a better interface to the same functionality.</p> <h2>STANDARDS</h2>
<p>C11, POSIX.1-2008.</p> <h2>HISTORY</h2>
<p>POSIX.1-2001, C99.</p> <h2>NOTES</h2>
<p>The behavior of <b>wctomb</b>() depends on the <b>LC_CTYPE</b> category of the current locale.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-mb_cur_max/">MB_CUR_MAX</a></b>(3), <b><a href="/docs/linux/man/3-mblen/">mblen</a></b>(3), <b><a href="/docs/linux/man/3-mbstowcs/">mbstowcs</a></b>(3), <b><a href="/docs/linux/man/3-mbtowc/">mbtowc</a></b>(3), <b><a href="/docs/linux/man/3-wcrtomb/">wcrtomb</a></b>(3), <b><a href="/docs/linux/man/3-wcstombs/">wcstombs</a></b>(3)</p>
